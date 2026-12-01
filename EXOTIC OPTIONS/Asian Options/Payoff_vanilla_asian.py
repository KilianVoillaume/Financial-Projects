import matplotlib.pyplot as plt
import numpy as np


# ----- Simulation -----

def gbm_paths(S0, r, sigma, T, n_steps, n_paths, rng):
    dt = T / n_steps
    z = rng.standard_normal((n_paths, n_steps))
    log_steps = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z
    return S0 * np.exp(np.hstack([np.zeros((n_paths, 1)), np.cumsum(log_steps, axis=1)]))


# ----- Parameters -----

S0, K, r, sigma, T = 100, 100, 0.05, 0.2, 1.0
n_steps, n_paths, highlight = 252, 50, 2
rng = np.random.default_rng(42)

paths = gbm_paths(S0, r, sigma, T, n_steps, n_paths, rng)
times = np.linspace(0, T, n_steps + 1)

S_T = paths[highlight, -1]
S_avg = paths[highlight].mean()
vanilla = max(S_T - K, 0)
asian = max(S_avg - K, 0)


# ----- Plots -----

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9))

# -- Paths, with one highlighted and its average --
ax1.plot(times, paths.T, color="grey", alpha=0.3)
ax1.plot(times, paths[highlight], "b-", lw=2, label="Highlighted path")
ax1.axhline(S_avg, color="green", ls="--", label=f"Path average = {S_avg:.2f}")
ax1.axhline(K, color="red", alpha=0.5, label=f"Strike = {K}")
ax1.set(title="Simulated Spot Paths", xlabel="Time (years)", ylabel="Spot")
ax1.legend()

# -- Payoff of each option on the highlighted path --
x = np.linspace(70, 140, 500)
ax2.plot(x, np.maximum(x - K, 0), "b-", lw=2, label="Vanilla call payoff max(S_T - K, 0)")
ax2.axhline(asian, color="green", ls="--", lw=2, label=f"Asian call payoff max(S_avg - K, 0) = {asian:.2f}")
ax2.plot(S_T, vanilla, "bo", ms=8, label=f"Vanilla at S_T = {S_T:.2f}: {vanilla:.2f}")
ax2.axvline(K, color="red", alpha=0.5)
ax2.set(title="Payoff: Vanilla vs Asian Call", xlabel="Spot at Expiry", ylabel="Payoff ($)")
ax2.legend()

for ax in (ax1, ax2):
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print(f"Vanilla payoff: {vanilla:.2f}   Asian payoff: {asian:.2f}   Difference: {vanilla - asian:.2f}")
