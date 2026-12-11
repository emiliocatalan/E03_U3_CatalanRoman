"""Regenera controles y figuras desde salidas reales, sin reemplazar casos fallidos.
Uso: python src/postproceso.py --apdl RUTA --convergencia RUTA [--parametrico RUTA]
Las rutas son carpetas generadas por los lanzadores docentes.
"""
import argparse
import csv
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from referencia import referencia

ROOT = Path(__file__).resolve().parents[1]
SALIDAS = ROOT / 'salidas'
FIGURAS = ROOT / 'informe/figures'
VARIABLES = ['u_c_mm', 'RAy_N', 'RBy_N', 'sx_m_MPa', 'sx_c_MPa']
UNIDADES = ['mm', 'N', 'N', 'MPa', 'MPa']


def leer(ruta):
    with (Path(ruta) / 'resultados.csv').open() as archivo:
        return list(csv.DictReader(archivo))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apdl', required=True)
    ap.add_argument('--convergencia', required=True)
    ap.add_argument('--parametrico')
    args = ap.parse_args()
    p = json.loads((ROOT / 'datos/modelo.json').read_text())
    apdl = json.loads((Path(args.apdl) / 'resultados_apdl.json').read_text())
    conv = leer(args.convergencia)
    param = leer(args.parametrico) if args.parametrico else []
    controles = []
    SALIDAS.mkdir(exist_ok=True)
    FIGURAS.mkdir(exist_ok=True)

    def agregar(caso, prueba, valor, ref, tol, unidad, cumple, nota=''):
        controles.append(dict(caso=caso, prueba=prueba, valor=valor,
                              referencia=ref, tolerancia=tol, unidad=unidad,
                              cumple=cumple, observacion=nota))

    def comparar(caso, prueba, valor, ref, porcentaje, unidad, nota=''):
        # Si la referencia es casi cero, usa tolerancia absoluta en la unidad original.
        if abs(ref) <= 1e-8:
            error = abs(valor-ref)
            tol = 1e-8
        else:
            error = 100*abs(valor-ref)/abs(ref)
            tol = porcentaje
            unidad = '%'
        agregar(caso, prueba, error, 0, tol, unidad, error <= tol, nota)

    for r in conv + param:
        if r['estado'] != 'ok':
            agregar(r['caso'], 'ejecucion', '', '', '', '', False, r['error'])
            continue
        q = float(r['q_N_mm']); ec = float(r['Ec_MPa'])
        carga = q*p['L_mm']
        ra = float(r['RAy_N']); rb = float(r['RBy_N'])
        comparar(r['caso'], 'resultante nodal', float(r['resultante_N']), -carga, 1e-8, 'N')
        comparar(r['caso'], 'equilibrio vertical', ra+rb, carga, 0.1, 'N')
        ref = referencia(p, q, ec)
        for k, unidad in zip(VARIABLES, UNIDADES):
            vr = -ref['flecha_mm'] if k == 'u_c_mm' else ref[k]
            v = float(r[k])
            agregar(r['caso'], 'EB '+k, v, vr, '', unidad, 'no aplica',
                    'Referencia analitica; diferencia porcentual = '+str(100*abs(v-vr)/abs(vr)) if vr != 0 else 'Referencia analitica; diferencia absoluta = '+str(abs(v-vr)))

    validos = [r for r in conv if r['estado'] == 'ok']
    mallas = {r['malla']:r for r in validos}
    carga_base = p['q_N_mm']*p['L_mm']
    comparar('APDL_M1','resultante nodal',apdl['FTOTAL'],-carga_base,1e-8,'N')
    comparar('APDL_M1','equilibrio vertical',apdl['RAY']+apdl['RBY'],carga_base,0.1,'N')
    if 'M1' in mallas:
        for k, a, u in zip(VARIABLES, ['UMID','RAY','RBY','SXM','SXC'], UNIDADES):
            # Criterio propio de equivalencia: 1e-6 relativo + 1e-6 en la unidad.
            v = float(mallas['M1'][k]); ref = apdl[a]
            tol = 1e-6 + 1e-6*abs(ref)
            agregar('M1','APDL-PyMAPDL '+k,abs(v-ref),0,tol,u,abs(v-ref)<=tol)

    cambios = []
    for anterior, fina in [('M1','M2'),('M2','M3')]:
        if anterior not in mallas or fina not in mallas:
            continue
        for k, u, tol in [('u_c_mm','mm',2.),('sx_m_MPa','MPa',5.),('sx_c_MPa','MPa',5.)]:
            v = float(mallas[anterior][k]); ref = float(mallas[fina][k])
            comparar(anterior+'-'+fina, 'cambio '+k, v, ref, tol, u)
            cambios.append(dict(anterior=anterior,fina=fina,variable=k,valor_anterior=v,valor_fino=ref,
                                 cambio_pct=100*abs(v-ref)/abs(ref) if abs(ref)>1e-8 else '',
                                 cambio_abs=abs(v-ref)))
    # Linealidad a Ec fijo, tomando q=8 como referencia. Tolerancia propia 0.1%.
    for ec in sorted({float(r['Ec_MPa']) for r in param}):
        grupo = [r for r in param if r['estado']=='ok' and float(r['Ec_MPa'])==ec]
        bases = [r for r in grupo if np.isclose(float(r['q_N_mm']),8.)]
        if not bases:
            continue
        for r in grupo:
            for k,u in zip(VARIABLES,UNIDADES):
                ref = float(bases[0][k])*float(r['q_N_mm'])/8.
                comparar(r['caso'],'linealidad '+k,float(r[k]),ref,0.1,u)

    with (SALIDAS/'verificacion.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['caso','prueba','valor','referencia','tolerancia','unidad','cumple','observacion']);w.writeheader();w.writerows(controles)
    with (SALIDAS/'convergencia_cambios.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=['anterior','fina','variable','valor_anterior','valor_fino','cambio_pct','cambio_abs']);w.writeheader();w.writerows(cambios)

    if validos:
        validos.sort(key=lambda r:int(r['nelem']))
        ne=[int(r['nelem']) for r in validos]
        ref=referencia(p,p['q_N_mm'],p['Ec_MPa'])
        plt.figure()
        plt.plot(ne,[abs(float(r['u_c_mm'])) for r in validos],'o-',label='PyMAPDL')
        plt.axhline(ref['flecha_mm'],linestyle='--',label='Euler-Bernoulli')
        plt.xlabel('Elementos');plt.ylabel('|UY| [mm]');plt.grid(True);plt.legend();plt.tight_layout()
        plt.savefig(FIGURAS/'convergencia.png',dpi=180);plt.close()
    if param:
        plt.figure()
        for ec in sorted({float(r['Ec_MPa']) for r in param}):
            g=sorted([r for r in param if r['estado']=='ok' and float(r['Ec_MPa'])==ec],key=lambda r:float(r['q_N_mm']))
            if g:
                plt.plot([float(r['q_N_mm']) for r in g],[abs(float(r['u_c_mm'])) for r in g],'o-',label='Ec = '+str(ec)+' MPa')
        plt.xlabel('q [N/mm]');plt.ylabel('|UY| [mm]');plt.grid(True)
        if any(r['estado']=='ok' for r in param):
            plt.legend();plt.tight_layout();plt.savefig(FIGURAS/'sensibilidad.png',dpi=180)
        plt.close()
    print('Controles:',SALIDAS/'verificacion.csv')
    for c in controles:
        if c['cumple'] is False:
            print('REVISAR:',c['caso'],c['prueba'],c['valor'],c['observacion'])
    for c in cambios:
        print(c)

if __name__=='__main__':
    main()
