from pathlib import Path
import csv, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pcc_ebid_power_grid.model import GridParams, simulate_grid, classify_regime
from pcc_ebid_power_grid.metrics import grid_metrics
ROOT=Path(__file__).resolve().parents[1]
# Noise changes occupancy entropy under ample regulation without forcing loss of synchrony.
rows=[]
for chaos in [0.0,0.10,0.25,0.50,0.80]:
  failures=0; vals=[]; fvals=[]
  for seed in range(20):
    sim=simulate_grid(GridParams(pressure=0.55,control=1.4,chaos=chaos,seed=seed))
    m=grid_metrics(sim); vals.append(m["phase_entropy_deficit"]); fvals.append(m["frequency_entropy"]); failures += classify_regime(sim)=="desynchronized"
  rows.append({"chaos":chaos,"mean_phase_entropy_deficit":sum(vals)/len(vals),"mean_frequency_entropy":sum(fvals)/len(fvals),"desync_trials":failures})
with open(ROOT/"outputs/results/falsification_noise.csv","w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
for r in rows: print(r)
