import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_vega(S, K, T, r, sigma):
    """Price change for a 1% move in volatility. Same for calls and puts."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return S * norm.pdf(d1) * np.sqrt(T) / 100


# ----- Parameters -----

K, T, r, sigma = 100, 0.5, 0.05, 0.2
vols = [0.1, 0.2, 0.3, 0.4, 0.5]
maturities = [0.25, 0.5, 1.0]
S = np.linspace(50, 150, 100)


# ----- Plots -----

fig, axs = plt.subplots(2, 2, figsize=(12, 10))
ylabel = "Vega (per 1% vol)"

# -- Base case --
vega = bs_vega(S, K, T, r, sigma)
axs[0, 0].plot(S, vega, "b-")
axs[0, 0].set(title="Vega vs Stock Price", ylim=(0, vega.max() * 1.1))

# -- Several volatilities --
for v in vols:
    axs[0, 1].plot(S, bs_vega(S, K, T, r, v), label=f"Vol {v:.0%}")
axs[0, 1].set_title("Vega for Different Volatilities")

# -- Several maturities --
for t in maturities:
    axs[1, 0].plot(S, bs_vega(S, K, t, r, sigma), label=f"T = {t * 12:.0f} months")
axs[1, 0].set_title("Vega for Different Maturities")

for ax in [axs[0, 0], axs[0, 1], axs[1, 0]]:
    ax.set(xlabel="Stock Price ($)", ylabel=ylabel)

# -- Vega against maturity for OTM, ATM and ITM calls --
T_range = np.linspace(0.1, 2, 100)
for s in [80, 100, 120]:
    axs[1, 1].plot(T_range, bs_vega(s, K, T_range, r, sigma), label=f"S = {s}")
axs[1, 1].set(title="Vega vs Time to Expiry", xlabel="Time to Expiry (years)", ylabel=ylabel)

for ax in axs.flat:
    ax.grid(True)
    if ax.get_legend_handles_labels()[0]:
        ax.legend()

plt.tight_layout()
plt.show()
