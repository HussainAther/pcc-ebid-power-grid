import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from pcc_ebid_power_grid.model import GridParams, simulate_grid, classify_regime, order_parameter
from pcc_ebid_power_grid.metrics import normalized_entropy, entropy_deficit

def test_entropy_bounds():
    x=np.linspace(-1,1,1000)
    h=normalized_entropy(x,bins=20,value_range=(-1,1))
    assert 0 <= h <= 1.0000001
    assert 0 <= entropy_deficit(x,bins=20,value_range=(-1,1)) <= 1.0000001

def test_reproducible():
    p=GridParams(seed=3,t_end=5)
    a=simulate_grid(p); b=simulate_grid(p)
    assert np.allclose(a["theta"],b["theta"])

def test_states_finite_and_order_bounded():
    s=simulate_grid(GridParams(seed=1,t_end=10))
    assert np.isfinite(s["theta"]).all() and np.isfinite(s["omega"]).all()
    r=order_parameter(s["theta"]); assert np.all((r>=0)&(r<=1.0000001))

def test_control_improves_nominal_regime():
    weak=simulate_grid(GridParams(pressure=1.8,control=0.18,chaos=0.06,seed=4))
    strong=simulate_grid(GridParams(pressure=1.8,control=1.4,chaos=0.06,seed=4))
    rank={"desynchronized":0,"stressed":1,"synchronized":2}
    assert rank[classify_regime(strong)] >= rank[classify_regime(weak)]
