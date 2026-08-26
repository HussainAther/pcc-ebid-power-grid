import numpy as np
from .model import order_parameter, failure_time


def normalized_entropy(values, bins=24, value_range=None):
    x = np.asarray(values, dtype=float).ravel()
    hist, _ = np.histogram(x, bins=bins, range=value_range)
    p = hist.astype(float)
    if p.sum() == 0:
        return 0.0
    p /= p.sum()
    p = p[p > 0]
    h = -np.sum(p * np.log(p))
    return float(h / np.log(bins))


def entropy_deficit(values, bins=24, value_range=None):
    return float(1.0 - normalized_entropy(values, bins=bins, value_range=value_range))


def grid_metrics(sim):
    p = sim["params"]
    t = sim["t"]
    mask = t >= p.disturbance_time
    omega = sim["omega"][mask]
    r = order_parameter(sim["theta"])[mask]
    centered_phase = np.angle(np.exp(1j * sim["theta"][mask])).ravel()
    return {
        "mean_order": float(np.mean(r)),
        "min_order": float(np.min(r)),
        "max_abs_frequency": float(np.max(np.abs(omega))),
        "rms_frequency": float(np.sqrt(np.mean(omega ** 2))),
        "phase_entropy": normalized_entropy(centered_phase, bins=30, value_range=(-np.pi, np.pi)),
        "phase_entropy_deficit": entropy_deficit(centered_phase, bins=30, value_range=(-np.pi, np.pi)),
        "frequency_entropy": normalized_entropy(omega, bins=30, value_range=(-1.5, 1.5)),
        "failure_time": failure_time(sim),
    }
