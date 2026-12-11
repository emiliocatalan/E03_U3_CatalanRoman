import sys
import json
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from referencia import seccion, referencia

p = json.loads((ROOT / 'datos/modelo.json').read_text())


def test_referencia_base():
    s = seccion(p, 30000.)
    r = referencia(p, 8., 30000.)
    assert np.isclose(s['ybar_mm'], 250.)
    assert np.isclose(s['D_N_mm2'], 17e12)
    assert np.isclose(r['flecha_mm'], 3.829656862745098)
    assert np.isclose(r['RAy_N'], 20000.)
    assert np.isclose(r['RBy_N'], 20000.)
    assert np.isclose(r['sx_m_MPa'], 1.4705882352941178)
    assert np.isclose(r['sx_c_MPa'], -4.411764705882353)


def test_sensibilidad_referencia():
    r = referencia(p, 8., 30000.)
    doble = referencia(p, 16., 30000.)
    for key in r:
        assert np.isclose(doble[key], 2*r[key])
    assert referencia(p, 8., 36000.)['flecha_mm'] < r['flecha_mm']
