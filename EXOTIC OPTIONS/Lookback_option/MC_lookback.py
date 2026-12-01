import matplotlib.pyplot as plt
import numpy as np


# ----- Simulation -----

S0, mu, sigma, T, N, n_paths = 100, 0.05, 0.2, 1.0, 252, 3
dt = T / N
z = np.random.default_rng(42).standard_normal((n_paths, N))
log_paths = np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z, axis=1)
paths = S0 * np.exp(np.hstack([np.zeros((n_paths, 1)), log_paths]))
t = np.linspace(0, T, N + 1)

running_max = np.maximum.accumulate(paths, axis=1)
running_min = np.minimum.accumulate(paths, axis=1)


# ----- Plots -----

fig, axs = plt.subplots(n_paths, 1, figsize=(14, 12), sharex=True)

for i, ax in enumerate(axs):
    # -- Floating-strike payoffs: call = S_T - min, put = max - S_T --
    call = paths[i, -1] - running_min[i, -1]
    put = running_max[i, -1] - paths[i, -1]

    ax.plot(t, paths[i], lw=2, label="Spot")
    ax.plot(t, running_max[i], "g--", lw=1.5, label="Running max (put strike)")
    ax.plot(t, running_min[i], "r--", lw=1.5, label="Running min (call strike)")
    ax.fill_between(t, paths[i], running_max[i], color="green", alpha=0.15)
    ax.fill_between(t, running_min[i], paths[i], color="red", alpha=0.15)
    ax.set(title=f"Path {i + 1}: lookback call pays {call:.2f}, lookback put pays {put:.2f}",
           ylabel="Price ($)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")

axs[-1].set_xlabel("Time (years)")
fig.suptitle("Floating-Strike Lookback Options: the payoff depends on the whole path")
plt.tight_layout()
plt.show()
