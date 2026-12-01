import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_prices(S, K, T, r, sigma, q=0.0):
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    call = S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    put = K * np.exp(-r * T) * norm.cdf(-d2) - S * np.exp(-q * T) * norm.cdf(-d1)
    return call, put


# ----- Parameters -----

base = {"S": 100, "K": 100, "T": 5, "r": 0.05, "sigma": 0.2, "q": 0.03}
ranges = {
    "T": ("Time to Maturity (years)", np.linspace(0.1, 2, 50)),
    "r": ("Risk-free Rate", np.linspace(0.01, 0.1, 50)),
    "sigma": ("Volatility", np.linspace(0.1, 0.5, 50)),
    "q": ("Dividend Yield", np.linspace(0.0, 0.06, 50)),
}


# ----- Plots -----

fig, axes = plt.subplots(2, 2, figsize=(10, 9))

for ax, (key, (label, x)) in zip(axes.flat, ranges.items()):
    call, put = bs_prices(**{**base, key: x})
    ax.plot(x, call, color="blue", label="Call")
    ax.plot(x, put, color="red", ls="--", label="Put")
    ax.set(title=f"Impact of {label.split(' (')[0]}", xlabel=label, ylabel="Option Price")
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.show()
