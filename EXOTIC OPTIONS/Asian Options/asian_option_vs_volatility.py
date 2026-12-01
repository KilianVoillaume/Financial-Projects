import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Pricing -----

def bs_call(S, K, r, sigma, T):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d1 - sigma * np.sqrt(T))


def asian_call_mc(S0, K, r, sigma, T, z):
    """Arithmetic-average call priced by Monte Carlo. z holds the normal draws
    (paths x steps) so every volatility uses the same random numbers."""
    dt = T / z.shape[1]
    log_paths = np.cumsum((r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z, axis=1)
    avg = S0 * np.exp(log_paths).mean(axis=1)
    return np.exp(-r * T) * np.maximum(avg - K, 0).mean()


# ----- Parameters -----

S0, K, r, T = 100, 100, 0.05, 1.0
vols = np.linspace(0.1, 0.5, 10)
z = np.random.default_rng(42).standard_normal((20_000, 252))

vanilla = bs_call(S0, K, r, vols, T)
asian = np.array([asian_call_mc(S0, K, r, v, T, z) for v in vols])

# -- Vega by finite differences between grid points --
mid = (vols[:-1] + vols[1:]) / 2
vanilla_vega = np.diff(vanilla) / np.diff(vols)
asian_vega = np.diff(asian) / np.diff(vols)


# ----- Plots -----

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

ax1.plot(vols, vanilla, "b-", lw=2.5, label="Vanilla call")
ax1.plot(vols, asian, "r-", lw=2.5, label="Asian call")
ax1.set(title="Option Value vs Volatility", xlabel="Volatility", ylabel="Price")

ax2.plot(mid, vanilla_vega, "b--", lw=2.5, label="Vanilla vega")
ax2.plot(mid, asian_vega, "r--", lw=2.5, label="Asian vega")
ax2.set(title="Vega (dPrice / dVol)", xlabel="Volatility", ylabel="Vega")

for ax in (ax1, ax2):
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.show()

for v, p_v, p_a in zip(vols, vanilla, asian):
    print(f"vol {v:.2f}   vanilla {p_v:7.4f}   asian {p_a:7.4f}")
print(f"Average Asian / vanilla vega ratio: {np.mean(asian_vega / vanilla_vega):.2f}")
