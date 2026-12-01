import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D


# ----- Simulation -----

def gbm_paths(S0, r, sigma, T, n_steps, n_paths, rng):
    """GBM paths, shape (n_paths, n_steps + 1), first column = S0."""
    dt = T / n_steps
    z = rng.standard_normal((n_paths, n_steps))
    log_steps = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z
    return S0 * np.exp(np.hstack([np.zeros((n_paths, 1)), np.cumsum(log_steps, axis=1)]))


# ----- Parameters -----

S0, r, sigma, T = 100, 0.05, 0.2, 1.0
n_steps, n_paths = 252, 15
rng = np.random.default_rng(42)

spot = gbm_paths(S0, r, sigma, T, n_steps, n_paths, rng)
time = np.linspace(0, T, n_steps + 1)

# -- Running average of the fixings observed so far (S0 excluded) --
avg = np.cumsum(spot[:, 1:], axis=1) / np.arange(1, n_steps + 1)
avg = np.hstack([spot[:, :1], avg])


# ----- Plot -----

colors = plt.cm.viridis(np.linspace(0, 0.8, n_paths))
plt.figure(figsize=(12, 8))
for i in range(n_paths):
    plt.plot(time, spot[i], color=colors[i], alpha=0.4, lw=1)
    plt.plot(time, avg[i], color=colors[i], alpha=0.8, lw=1.5, ls="--")

plt.legend(handles=[
    Line2D([0], [0], color="grey", alpha=0.4, label="Spot price"),
    Line2D([0], [0], color="grey", ls="--", label="Running average"),
], loc="upper left")
plt.title("Spot vs Running Average: the average is smoother and lags the spot")
plt.xlabel("Time (years)")
plt.ylabel("Price")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
