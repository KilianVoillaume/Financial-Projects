import matplotlib.pyplot as plt
import numpy as np


# ----- Parameters -----

S0, mu, sigma, T, N, K = 100, 0.05, 0.25, 1.0, 252, 105
dt = T / N
t = np.linspace(0, T, N + 1)
rng = np.random.default_rng(42)


# ----- Path selection -----

def gbm_path():
    z = rng.standard_normal(N)
    return S0 * np.exp(np.concatenate([[0], np.cumsum((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z)]))


# -- Draw paths until one ends below the strike and well above its minimum:
#    the case where the lookback pays and the vanilla does not --
for _ in range(500):
    path = gbm_path()
    if path[-1] < K and path[-1] - path.min() > 5:
        break

S_T, S_min = path[-1], path.min()
vanilla = max(S_T - K, 0)
lookback = S_T - S_min


# ----- Plots -----

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 11), gridspec_kw={"height_ratios": [2, 1]})

# -- Path and running minimum --
ax1.plot(t, path, "b-", lw=2, label="Spot")
ax1.plot(t, np.minimum.accumulate(path), "r--", lw=1.5, label="Running minimum (floating strike)")
ax1.axhline(K, color="g", ls="-.", label=f"Vanilla strike {K}")
ax1.plot(t[path.argmin()], S_min, "ro")
ax1.plot(T, S_T, "bo")
ax1.set(title="Spot Path and Running Minimum", xlabel="Time (years)", ylabel="Price ($)")
ax1.grid(True, alpha=0.3)
ax1.legend()

# -- Payoffs --
bars = ax2.bar(["Vanilla call\nmax(S_T - K, 0)", "Lookback call\nS_T - S_min"],
               [vanilla, lookback], color=["green", "red"], alpha=0.7)
ax2.bar_label(bars, fmt="$%.2f")
ax2.set(title="Payoff on this Path", ylabel="Payoff ($)")
ax2.grid(True, axis="y", alpha=0.3)

plt.tight_layout()
plt.show()

print(f"S_T = {S_T:.2f}, S_min = {S_min:.2f}, K = {K}")
print(f"Vanilla payoff: {vanilla:.2f}   Lookback payoff: {lookback:.2f}")
