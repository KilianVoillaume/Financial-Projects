import matplotlib.pyplot as plt
import numpy as np


# ----- Simulation -----

def gbm_paths(S0, mu, sigma, T, n_steps, n_paths, rng):
    dt = T / n_steps
    z = rng.standard_normal((n_paths, n_steps))
    log_steps = (mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z
    return S0 * np.exp(np.hstack([np.zeros((n_paths, 1)), np.cumsum(log_steps, axis=1)]))


# ----- Parameters -----

S0, mu, sigma, T = 100, 0.05, 0.2, 1.0
n_steps, n_paths = 100, 500
barrier = 80
barrier_type = "knock-in"  # or "knock-out"

paths = gbm_paths(S0, mu, sigma, T, n_steps, n_paths, np.random.default_rng(0))
time = np.linspace(0, T, n_steps + 1)

# -- A down barrier is hit if the path ever trades at or below it --
hit = (paths <= barrier).any(axis=1)


# ----- Plot -----

plt.figure(figsize=(12, 8))
plt.plot(time, paths[~hit].T, color="green", alpha=0.3)
plt.plot(time, paths[hit].T, color="red", alpha=0.3)
plt.axhline(barrier, color="black", ls="--", lw=2, label=f"Barrier ({barrier})")
plt.plot([], [], color="green", label=f"Barrier not touched: {(~hit).sum()}")
plt.plot([], [], color="red", label=f"Barrier touched ({barrier_type}): {hit.sum()}")

plt.title(f"Monte Carlo Paths with a Down {barrier_type.title()} Barrier")
plt.xlabel("Time (years)")
plt.ylabel("Asset Price")
plt.legend(loc="upper left")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print(f"Paths touching the barrier: {hit.sum()} / {n_paths} ({hit.mean():.1%})")
