import matplotlib.pyplot as plt
import numpy as np


# ----- Parameters -----

S0, r, sigma, T = 100, 0.05, 0.20, 1.0
n_sims, n_periods = 10_000, 12          # monthly resets
local_cap, local_floor = 0.05, -0.01    # on each monthly return
global_cap, global_floor = 0.20, 0.02   # on the sum of monthly returns


# ----- Simulation -----

dt = T / n_periods
z = np.random.default_rng(42).standard_normal((n_sims, n_periods))
monthly = np.exp((r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z) - 1
S_T = S0 * np.prod(1 + monthly, axis=1)

# -- Payoffs --
vanilla = np.maximum(S_T - S0, 0)
cliquet = S0 * np.clip(np.clip(monthly, local_floor, local_cap).sum(axis=1), global_floor, global_cap)


# ----- Plot -----

plt.figure(figsize=(14, 8))
bins = np.linspace(0, max(vanilla.max(), cliquet.max()), 80)
plt.hist(vanilla, bins, density=True, alpha=0.5, color="blue", label="Vanilla ATM call")
plt.hist(cliquet, bins, density=True, alpha=0.5, color="green", label="Cliquet")
plt.axvline(vanilla.mean(), color="blue", ls="--", label=f"Vanilla mean {vanilla.mean():.2f}")
plt.axvline(cliquet.mean(), color="green", ls="--", label=f"Cliquet mean {cliquet.mean():.2f}")
plt.axvline(S0 * global_floor, color="red", label=f"Global floor {global_floor:.0%}")
plt.axvline(S0 * global_cap, color="purple", label=f"Global cap {global_cap:.0%}")
plt.title(f"Payoff Distribution: Cliquet (monthly cap {local_cap:.0%}, floor {local_floor:.0%}) vs Vanilla Call")
plt.xlabel("Payoff ($)")
plt.ylabel("Density")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# ----- Summary -----

for name, x in [("Vanilla", vanilla), ("Cliquet", cliquet)]:
    print(f"{name:8s} mean {x.mean():6.2f}  std {x.std():6.2f}  min {x.min():6.2f}  max {x.max():6.2f}")
