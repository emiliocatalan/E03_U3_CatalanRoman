"""Modelo docente completado: metodos PyMAPDL, U3L5 y U3L7."""
import math
from malla_2d import crear_malla, fuerzas_superiores

def propiedades(mapdl,p,Ec):
    """PLANE182, KEYOPT(1)=2, KEYOPT(3)=3, R(1)=b.
    Material 1: Em,num. Material 2: Ec,nuc. Activar TYPE,REAL.
    """
    mapdl.et(1, p['tipo'])
    mapdl.keyopt(1, 1, p['keyopt_1'])
    mapdl.keyopt(1, 3, p['keyopt_3'])
    mapdl.r(1, p['b_mm'])
    mapdl.mp('EX', 1, p['Em_MPa'])
    mapdl.mp('PRXY', 1, p['num'])
    mapdl.mp('EX', 2, Ec)
    mapdl.mp('PRXY', 2, p['nuc'])
    mapdl.type(1)
    mapdl.real(1)

def contorno_y_carga(mapdl,malla,q):
    """UX=UY=0 en A; UY=0 en B. Sin otras restricciones.
    Use fuerzas_superiores para una resultante -q*L. Restaure selecciones.
    """
    mapdl.allsel('ALL')
    mapdl.d(malla.apoyo_a, 'UX', 0)
    mapdl.d(malla.apoyo_a, 'UY', 0)
    mapdl.d(malla.apoyo_b, 'UY', 0)
    fuerzas = fuerzas_superiores(malla, q)
    resultante = sum(f for _, f in fuerzas)
    esperado = -q * malla.dx * (len(malla.superiores) - 1)
    if not math.isclose(resultante, esperado, rel_tol=1e-10, abs_tol=1e-6):
        raise ValueError('Resultante nodal incorrecta')
    with mapdl.non_interactive:
        for nodo, fuerza in fuerzas:
            mapdl.f(int(nodo), 'FY', float(fuerza))
    mapdl.allsel('ALL')
    return float(resultante)

def extraer(mapdl,malla):
    """POST1 y SET,LAST ya activos. Devuelva:
    u_c_mm, RAy_N, RBy_N, sx_m_MPa, sx_c_MPa.
    Consulte las tensiones S,X en (L/2,hm/2) y (L/2,hm+hc/2), por material.
    No use tensiones maximas en apoyos como cantidad de convergencia.
    Los IDs de consulta estan en malla.consulta_u, consulta_m y consulta_c.
    Ejemplo de consulta: mapdl.get_value('NODE',malla.consulta_u,'U','Y').
    """
    mapdl.allsel('ALL')
    uy = mapdl.get_value('NODE', malla.consulta_u, 'U', 'Y')
    ra = mapdl.get_value('NODE', malla.apoyo_a, 'RF', 'FY')
    rb = mapdl.get_value('NODE', malla.apoyo_b, 'RF', 'FY')
    # Recuperacion nodal con elementos seleccionados por material.
    mapdl.esel('S', 'MAT', vmin=1)
    sx_m = mapdl.get_value('NODE', malla.consulta_m, 'S', 'X', 'ESOL')
    mapdl.allsel('ALL')
    mapdl.esel('S', 'MAT', vmin=2)
    sx_c = mapdl.get_value('NODE', malla.consulta_c, 'S', 'X', 'ESOL')
    mapdl.allsel('ALL')
    return {'u_c_mm': float(uy), 'RAy_N': float(ra), 'RBy_N': float(rb),
            'sx_m_MPa': float(sx_m), 'sx_c_MPa': float(sx_c)}

def ejecutar_caso(mapdl,p,malla_data,q,Ec,log_path):
    mapdl.finish(); mapdl.clear(); mapdl.prep7()
    propiedades(mapdl,p,Ec)
    m=crear_malla(malla_data['nx'],malla_data['nym'],malla_data['nyc'],p['L_mm'],p['hm_mm'],p['hc_mm'])
    # Geometria suministrada: no modifica la definicion mecanica.
    with mapdl.non_interactive:
        for nid,x,y in m.nodos:mapdl.n(int(nid),float(x),float(y),0.)
        for eid,mat,n1,n2,n3,n4 in m.elementos:
            mapdl.mat(int(mat)); mapdl.e(int(n1),int(n2),int(n3),int(n4))
    resultante = contorno_y_carga(mapdl,m,q)
    mapdl.allsel('ALL');mapdl.finish();mapdl.slashsolu()
    mapdl.antype('STATIC');mapdl.nlgeom('OFF');mapdl.outres('ALL','ALL')
    response=mapdl.solve()
    log_path.write_text(str(response),encoding='utf-8')
    mapdl.finish();mapdl.post1();mapdl.set('LAST');mapdl.rsys(0);mapdl.allsel('ALL')
    out=extraer(mapdl,m)
    for key in ['u_c_mm','RAy_N','RBy_N','sx_m_MPa','sx_c_MPa']:
        if key not in out or not math.isfinite(float(out[key])):
            raise ValueError('Salida ausente/no finita: '+key)
    mapdl.allsel('ALL');mapdl.finish()
    return dict(out,nelem=len(m.elementos),nnodos=len(m.nodos),resultante_N=resultante)
