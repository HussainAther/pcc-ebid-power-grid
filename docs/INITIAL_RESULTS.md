# Initial Results — v1

## Regime structure

The starter Pressure × Control sweep contains all three intended physical regimes:

- **44 synchronized**
- **24 stressed**
- **86 desynchronized**

across 154 parameter combinations at fixed Chaos = 0.05.

Representative cases separate cleanly in the physical ground truth:

| Case | Mean order | Max |frequency| | Phase entropy deficit | Regime |
|---|---:|---:|---:|---|
| synchronized | 0.991 | 0.211 | 0.731 | synchronized |
| stressed | 0.942 | 0.243 | 0.566 | stressed |
| desynchronized | 0.493 | 6.197 | ~0.0003 | desynchronized |

The desynchronized case approaches nearly uniform wrapped phase occupancy, so its phase entropy is almost maximal and its entropy deficit approaches zero.

## EBID interpretation

In this toy model, phase entropy deficit changes strongly across synchronization regimes. That is **not yet evidence that it is an early-warning observable**. It may simply be a contemporaneous measure of phase organization.

The physical instability label is defined independently using order loss and persistent frequency deviation.

## Falsification result

At low Pressure (0.55) and strong Control (1.4), increasing Chaos from 0 to 0.8 changes trajectory statistics while producing **0 desynchronizations in 20 trials at every tested noise level**.

Phase entropy deficit shifts from roughly 0.731 to 0.688, while frequency entropy rises more visibly at the largest noise levels. Thus entropy-derived observables can respond to stochastic variability without a grid-stability transition.

## v1 conclusion

Supported at the toy-model level:

- Pressure relative to Control produces a synchronization boundary.
- Entropy-derived phase occupancy distinguishes strongly ordered from desynchronized states.

Not established:

- EBID gives advance warning of instability;
- EBID outperforms order parameter, frequency nadir, RoCoF, or other grid metrics;
- the result generalizes across topology or realistic power-system models.
