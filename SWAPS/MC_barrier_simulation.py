import matplotlib.pyplot as plt
import numpy as np


# ----- Parameters -----

S0, K, barrier, r, sigma, T = 100, 100, 125, 0.05, 0.2, 1.0
n_steps, n_paths = 252, 50
rng = np.random.default_rng(7)


# ----- Simulation of an up-and-out call -----

dt = T / n_steps
z = rng.standard_normal((n_steps, n_paths))
paths = S0 * np.exp(np.vstack([np.zeros(n_paths), np.cumsum((r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z, axis=0)]))

knocked_out = (paths >= barrier).any(axis=0)
payoff = np.where(knocked_out, 0, np.maximum(paths[-1] - K, 0))
alive_itm = ~knocked_out & (payoff > 0)
alive_otm = ~knocked_out & (payoff == 0)


# ----- Plot -----

time = np.linspace(0, T, n_steps + 1)
plt.figure(figsize=(10, 6))
plt.plot(time, paths[:, ~knocked_out], color="grey", alpha=0.3)
plt.plot(time, paths[:, knocked_out], color="red", alpha=0.7)
plt.plot([], [], color="red", label=f"Knocked out: {knocked_out.sum()}")
plt.scatter(np.full(alive_itm.sum(), T), paths[-1, alive_itm], color="green", zorder=3, label="Alive, in the money")
plt.scatter(np.full(alive_otm.sum(), T), paths[-1, alive_otm], color="orange", zorder=3, label="Alive, out of the money")
plt.axhline(barrier, color="black", ls="--", label=f"Barrier {barrier}")
plt.axhline(K, color="blue", ls=":", label=f"Strike {K}")
plt.title("Up-and-Out Call: Simulated Paths")
plt.xlabel("Time (years)")
plt.ylabel("Spot")
plt.legend(loc="upper left")
plt.tight_layout()
plt.show()

print(f"Monte Carlo price ({n_paths} paths, indicative only): {np.exp(-r * T) * payoff.mean():.2f}")
