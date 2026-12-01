import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from scipy.stats import norm


# ----- Model -----

def bs_prices(S, K, T, r, sigma, q):
    """Call and put prices. Works on broadcast arrays."""
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    call = S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    put = K * np.exp(-r * T) * norm.cdf(-d2) - S * np.exp(-q * T) * norm.cdf(-d1)
    return call, put


# ----- Parameters -----

base = {"K": 100, "T": 1.0, "r": 0.05, "sigma": 0.2, "q": 0.02}
spots = np.linspace(80, 120, 10)

# -- Parameter shown on the y-axis of each heatmap --
grids = {
    "T": ("Time to maturity", np.linspace(0.1, 2, 10)),
    "sigma": ("Volatility", np.linspace(0.1, 0.5, 10)),
    "r": ("Interest rate", np.linspace(0.01, 0.1, 10)),
    "q": ("Dividend yield", np.linspace(0, 0.05, 10)),
}


# ----- Heatmaps -----

figs = {name: plt.subplots(2, 2, figsize=(13, 10)) for name in ["Call", "Put"]}

for i, (key, (label, values)) in enumerate(grids.items()):
    # -- Rows = varied parameter, columns = spot --
    params = {**base, key: values[:, None]}
    call, put = bs_prices(spots[None, :], **params)

    for name, prices in [("Call", call), ("Put", put)]:
        ax = figs[name][1].flat[i]
        sns.heatmap(prices, xticklabels=spots.round(1), yticklabels=values.round(2),
                    annot=True, fmt=".2f", cmap="viridis", ax=ax)
        ax.set(title=f"Impact of {label}", xlabel="Spot Price", ylabel=label)

for name, (fig, _) in figs.items():
    fig.suptitle(f"{name} Price Heatmaps", fontsize=16)
    fig.tight_layout()

plt.show()
