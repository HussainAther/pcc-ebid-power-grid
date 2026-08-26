# PCC/EBID Power Grid

A synthetic research benchmark for **Pressure–Chaos–Control (PCC)** and **Entropy-Based Instability Dynamics (EBID)** in a small power-grid synchronization model.

This is not an operational grid simulator or reliability tool.

## PCC mapping

- **Pressure:** transfer/load stress (balanced power injections and disturbance)
- **Chaos:** stochastic fluctuations
- **Control:** damping and secondary regulation

The model uses a small network of second-order swing-like oscillators. Grid instability is defined independently of entropy using persistent frequency deviation and phase-synchronization loss.

## Core question

> Do entropy-derived state-occupancy observables add information about an approach to loss of synchrony beyond standard physical grid variables?

The v1 repo is intentionally allowed to answer **no**.

## Experiments

```bash
PYTHONPATH=src python experiments/001_baseline_regimes.py
PYTHONPATH=src python experiments/002_pcc_sweep.py
PYTHONPATH=src python experiments/003_ebid_observables.py
PYTHONPATH=src python experiments/004_falsification.py
pytest -q
```

See `docs/INITIAL_RESULTS.md` after the starter experiments are run.

## v1 snapshot

The starter sweep produces 44 synchronized, 24 stressed, and 86 desynchronized parameter points. Wrapped-phase entropy deficit separates strongly ordered from desynchronized states, but the noise-only null shows that entropy statistics can move without loss of synchrony. See `docs/INITIAL_RESULTS.md`.
