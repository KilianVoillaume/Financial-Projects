import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Pricing -----

def bs_call(S, K, T, r, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d1 - sigma * np.sqrt(T))


def up_and_out_call(S, K, H, T, r, sigma):
    """Closed form for H > K (Hull, ch. 26): up-and-out = vanilla - up-and-in."""
    v = sigma * np.sqrt(T)
    lam = (r + 0.5 * sigma**2) / sigma**2
    x1 = np.log(S / H) / v + lam * v
    y = np.log(H**2 / (S * K)) / v + lam * v
    y1 = np.log(H / S) / v + lam * v
    up_in = (S * norm.cdf(x1) - K * np.exp(-r * T) * norm.cdf(x1 - v)
             - S * (H / S) ** (2 * lam) * (norm.cdf(-y) - norm.cdf(-y1))
             + K * np.exp(-r * T) * (H / S) ** (2 * lam - 2) * (norm.cdf(-y + v) - norm.cdf(-y1 + v)))
    return np.where(S < H, bs_call(S, K, T, r, sigma) - up_in, 0.0)


# ----- Greeks by finite differences -----

def greeks(price_fn, S, sigma, dS=0.01, dvol=0.001):
    gamma = (price_fn(S + dS, sigma) - 2 * price_fn(S, sigma) + price_fn(S - dS, sigma)) / dS**2
    vega = (price_fn(S, sigma + dvol) - price_fn(S, sigma - dvol)) / (2 * dvol) / 100  # per 1% vol
    return gamma, vega


# ----- Parameters -----

K, H, T, r, sigma = 100, 110, 0.5, 0.03, 0.2
S = np.linspace(70, H - 0.05, 500)

vanilla = greeks(lambda s, v: bs_call(s, K, T, r, v), S, sigma)
barrier = greeks(lambda s, v: up_and_out_call(s, K, H, T, r, v), S, sigma)


# ----- Plots -----

fig, axs = plt.subplots(1, 2, figsize=(15, 6))
for ax, i, name in [(axs[0], 0, "Gamma"), (axs[1], 1, "Vega (per 1% vol)")]:
    ax.plot(S, vanilla[i], "--", color="grey", label="Vanilla call")
    ax.plot(S, barrier[i], lw=2, label=f"Up-and-out call (H = {H})")
    ax.axvline(H, color="red", ls=":", label="Barrier")
    ax.axhline(0, color="black", lw=0.8)
    ax.set(title=f"{name}: sign flip and spike near the barrier", xlabel="Spot", ylabel=name)
    ax.grid(True, alpha=0.3)
    ax.legend()

plt.tight_layout()
plt.show()
