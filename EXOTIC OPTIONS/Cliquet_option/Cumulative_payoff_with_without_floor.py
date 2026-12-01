import matplotlib.pyplot as plt
import numpy as np


# ----- Parameters -----

S0, drift, vol = 100, 0.05, 0.2
years, steps_per_year = 5, 252
cap, floor = 0.08, -0.03  # applied to each annual return
rng = np.random.default_rng(42)


# ----- Simulation -----

dt = 1 / steps_per_year
z = rng.standard_normal(years * steps_per_year)
path = S0 * np.exp(np.concatenate([[0], np.cumsum((drift - 0.5 * vol**2) * dt + vol * np.sqrt(dt) * z)]))

# -- Annual resets: raw returns and returns clipped between floor and cap --
resets = np.arange(years + 1) * steps_per_year
raw = path[resets[1:]] / path[resets[:-1]] - 1
clipped = np.clip(raw, floor, cap)
cum_raw = np.cumprod(1 + raw) - 1
cum_clipped = np.cumprod(1 + clipped) - 1
labels = [f"Year {i}" for i in range(1, years + 1)]


# ----- Plots -----

fig, axs = plt.subplots(3, 1, figsize=(14, 11))

axs[0].plot(path, color="grey", lw=1)
axs[0].plot(resets, path[resets], "ro", ms=8)
axs[0].set(title="Asset Path with Annual Reset Dates", ylabel="Price")

# -- Period returns --
idx = np.arange(years)
axs[1].bar(idx - 0.175, raw, 0.35, label="Raw return", color="blue", alpha=0.7)
axs[1].bar(idx + 0.175, clipped, 0.35, label="Capped / floored", color="green", alpha=0.7)
axs[1].axhline(cap, color="r", ls="--", label=f"Cap {cap:.0%}")
axs[1].axhline(floor, color="orange", ls="--", label=f"Floor {floor:.0%}")
axs[1].set(title="Annual Returns", ylabel="Return", xticks=idx, xticklabels=labels)

# -- Compounded returns --
axs[2].plot(labels, cum_raw, "b-o", lw=2, label="Raw")
axs[2].plot(labels, cum_clipped, "g-o", lw=2, label="Capped / floored")
axs[2].set(title="Cumulative Return", ylabel="Cumulative Return")

for ax in axs:
    ax.grid(True, alpha=0.3)
for ax in axs[1:]:
    ax.legend()

plt.tight_layout()
plt.show()

for lab, a, b in zip(labels, raw, clipped):
    print(f"{lab}: raw {a:+.2%}   clipped {b:+.2%}")
print(f"Final: raw {cum_raw[-1]:+.2%}   cliquet {cum_clipped[-1]:+.2%}")
