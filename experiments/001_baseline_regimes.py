from pathlib import Path
import csv, sys
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pcc_ebid_power_grid.model import GridParams, simulate_grid, classify_regime, order_parameter
from pcc_ebid_power_grid.metrics import grid_metrics

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "synchronized": dict(pressure=0.55, control=1.35, chaos=0.01),
    "stressed": dict(pressure=1.55, control=0.72, chaos=0.04),
    "desynchronized": dict(pressure=2.30, control=0.20, chaos=0.10),
}
rows=[]
fig, axes = plt.subplots(3,1,figsize=(8,8),sharex=True)
for ax,(name,kw) in zip(axes,CASES.items()):
    sim=simulate_grid(GridParams(**kw, seed=7))
    m=grid_metrics(sim); m.update(case=name, regime=classify_regime(sim)); rows.append(m)
    ax.plot(sim["t"], order_parameter(sim["theta"]), label=f"{name}: {m['regime']}")
    ax.axvline(sim["params"].disturbance_time, ls="--", lw=1)
    ax.set_ylabel("order r"); ax.legend()
axes[-1].set_xlabel("time")
fig.tight_layout(); fig.savefig(ROOT/"outputs/figures/baseline_regimes.png",dpi=160); plt.close(fig)
with open(ROOT/"outputs/results/baseline_regimes.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
for r in rows: print(r)
