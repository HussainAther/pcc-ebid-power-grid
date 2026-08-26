from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class GridParams:
    n: int = 12
    t_end: float = 80.0
    dt: float = 0.02
    coupling: float = 1.25
    pressure: float = 1.0
    control: float = 1.0
    chaos: float = 0.02
    disturbance_time: float = 25.0
    disturbance_size: float = 0.65
    seed: int = 0


def adjacency_ring_chords(n: int) -> np.ndarray:
    A = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in ((i - 1) % n, (i + 1) % n, (i + n // 2) % n):
            A[i, j] = A[j, i] = 1.0
    return A


def _balanced_injections(n: int, pressure: float) -> np.ndarray:
    # Bulk transfer: one half generates and the other consumes; net injection is zero.
    base = np.ones(n, dtype=float)
    base[n // 2:] = -1.0
    return 0.62 * pressure * base


def simulate_grid(params: GridParams):
    rng = np.random.default_rng(params.seed)
    n_steps = int(round(params.t_end / params.dt)) + 1
    t = np.linspace(0.0, params.t_end, n_steps)
    A = adjacency_ring_chords(params.n)
    theta = np.zeros((n_steps, params.n), dtype=float)
    omega = np.zeros_like(theta)
    theta[0] = rng.normal(0.0, 0.03, params.n)
    omega[0] = rng.normal(0.0, 0.01, params.n)
    injections = _balanced_injections(params.n, params.pressure)
    M = 1.0
    damping = 0.10 + 0.72 * params.control

    for k in range(n_steps - 1):
        th = theta[k]
        om = omega[k]
        # A balanced transfer shock increases stress but does not inject net power.
        shock = np.zeros(params.n)
        if t[k] >= params.disturbance_time:
            shock[1] -= params.disturbance_size
            shock[0] += params.disturbance_size
        phase_diff = th[:, None] - th[None, :]
        electrical = params.coupling * np.sum(A * np.sin(phase_diff), axis=1)
        accel = (injections + shock - electrical - damping * om) / M
        accel += params.chaos * rng.normal(size=params.n)
        omega[k + 1] = om + params.dt * accel
        theta[k + 1] = th + params.dt * omega[k + 1]
        # Remove arbitrary reference angle only; dynamics are unchanged.
        theta[k + 1] -= np.mean(theta[k + 1])
    return {"t": t, "theta": theta, "omega": omega, "params": params}


def order_parameter(theta: np.ndarray) -> np.ndarray:
    return np.abs(np.mean(np.exp(1j * theta), axis=1))


def classify_regime(sim) -> str:
    t = sim["t"]
    omega = sim["omega"]
    r = order_parameter(sim["theta"])
    mask = t >= (sim["params"].disturbance_time + 15.0)
    max_freq = float(np.quantile(np.max(np.abs(omega[mask]), axis=1), 0.95))
    mean_r = float(np.mean(r[mask]))
    if max_freq >= 0.70 or mean_r < 0.48:
        return "desynchronized"
    if max_freq >= 0.28 or mean_r < 0.95:
        return "stressed"
    return "synchronized"


def failure_time(sim, freq_threshold: float = 0.70, r_threshold: float = 0.48, persistence: float = 1.0):
    t, omega = sim["t"], sim["omega"]
    r = order_parameter(sim["theta"])
    bad = (np.max(np.abs(omega), axis=1) >= freq_threshold) | (r < r_threshold)
    need = max(1, int(round(persistence / sim["params"].dt)))
    run = 0
    for i, flag in enumerate(bad):
        run = run + 1 if flag else 0
        if run >= need:
            return float(t[i - need + 1])
    return float("nan")
