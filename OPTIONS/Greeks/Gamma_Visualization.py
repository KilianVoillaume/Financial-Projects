import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_gamma(S, K, T, r, sigma):
    """Same for calls and puts."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.pdf(d1) / (S * sigma * np.sqrt(T))


# ----- Parameters -----

K, T, r, sigma = 100, 0.5, 0.05, 0.2
vols = [0.1, 0.2, 0.3, 0.4, 0.5]
S = np.linspace(50, 150, 100)


# ----- Plots -----

fig, axs = plt.subplots(1, 2, figsize=(12, 5))

# -- Base volatility --
axs[0].plot(S, bs_gamma(S, K, T, r, sigma), "b-")
axs[0].set_title("Gamma vs Stock Price")

# -- Several volatilities: low vol concentrates gamma around the strike --
for v in vols:
    axs[1].plot(S, bs_gamma(S, K, T, r, v), label=f"Vol {v:.0%}")
axs[1].set(title="Gamma for Different Volatilities", ylim=(0, 0.1))
axs[1].legend()

for ax in axs:
    ax.set(xlabel="Stock Price ($)", ylabel="Gamma")
    ax.grid(True)

plt.tight_layout()
plt.show()
