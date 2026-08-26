from pathlib import Path
import csv, sys
import numpy as np
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pcc_ebid_power_grid.model import GridParams, simulate_grid, classify_regime
from pcc_ebid_power_grid.metrics import grid_metrics
ROOT=Path(__file__).resolve().parents[1]
pressures=np.linspace(0.35,4.2,14); controls=np.linspace(0.10,1.50,11)
rows=[]; code={"synchronized":0,"stressed":1,"desynchronized":2}; Z=np.zeros((len(controls),len(pressures)))
for iy,c in enumerate(controls):
  for ix,p in enumerate(pressures):
    sim=simulate_grid(GridParams(pressure=float(p),control=float(c),chaos=0.05,t_end=65,seed=11))
    reg=classify_regime(sim); m=grid_metrics(sim)
    rows.append({"pressure":p,"control":c,"chaos":0.05,"regime":reg,**m}); Z[iy,ix]=code[reg]
with open(ROOT/"outputs/results/pcc_sweep.csv","w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
fig,ax=plt.subplots(figsize=(7,5)); im=ax.imshow(Z,origin="lower",aspect="auto",extent=[pressures[0],pressures[-1],controls[0],controls[-1]],vmin=0,vmax=2)
ax.set(xlabel="Pressure: transfer/load stress",ylabel="Control: regulation",title="PCC grid regimes")
fig.colorbar(im,ax=ax,ticks=[0,1,2],label="0 sync, 1 stressed, 2 desync");fig.tight_layout();fig.savefig(ROOT/"outputs/figures/pcc_sweep.png",dpi=160);plt.close(fig)
from collections import Counter
print(Counter(r["regime"] for r in rows))
