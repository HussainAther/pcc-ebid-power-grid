from pathlib import Path
import csv, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pcc_ebid_power_grid.model import GridParams, simulate_grid, classify_regime
from pcc_ebid_power_grid.metrics import grid_metrics
ROOT=Path(__file__).resolve().parents[1]
rows=[]
for p in [0.55,0.9,1.25,1.6,1.95,2.3]:
  sim=simulate_grid(GridParams(pressure=p,control=0.65,chaos=0.04,seed=19))
  rows.append({"pressure":p,"regime":classify_regime(sim),**grid_metrics(sim)})
with open(ROOT/"outputs/results/ebid_observables.csv","w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for r in rows: print(r)
