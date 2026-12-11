"""Referencia Euler-Bernoulli, independiente del solver; unidades N-mm-MPa.
Basada en U3L5, diapositiva 15, y el ejemplo docente referencias.py (ancho adaptado al encargo).
"""
def seccion(p, Ec):
    b = p['b_mm']
    hm = p['hm_mm']
    hc = p['hc_mm']
    Em = p['Em_MPa']
    Am = b * hm
    Ac = b * hc
    ym = hm / 2
    yc = hm + hc / 2
    Im = b * hm**3 / 12
    Ic = b * hc**3 / 12
    ybar = (Em * Am * ym + Ec * Ac * yc) / (Em * Am + Ec * Ac)
    D = Em * (Im + Am * (ym - ybar)**2) + Ec * (Ic + Ac * (yc - ybar)**2)
    return {'ybar_mm': ybar, 'D_N_mm2': D}


def referencia(p, q, Ec):
    L = p['L_mm']
    Em = p['Em_MPa']
    hm = p['hm_mm']
    hc = p['hc_mm']
    s = seccion(p, Ec)
    ybar = s['ybar_mm']
    D = s['D_N_mm2']
    M = q * L**2 / 8
    return {
        'flecha_mm': 5 * q * L**4 / (384 * D),
        'RAy_N': q * L / 2,
        'RBy_N': q * L / 2,
        'sx_m_MPa': -Em * M * (hm / 2 - ybar) / D,
        'sx_c_MPa': -Ec * M * (hm + hc / 2 - ybar) / D
    }
