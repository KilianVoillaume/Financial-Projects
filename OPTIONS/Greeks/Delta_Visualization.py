import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_delta(S, K, T, r, sigma, option_type="call"):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.cdf(d1) if option_type == "call" else norm.cdf(d1) - 1


# ----- Parameters -----

K, T, r, sigma = 100, 0.5, 0.05, 0.2
vols = [0.1, 0.2, 0.3, 0.4, 0.5]
S = np.linspace(50, 150, 100)


# ----- Plots -----

fig, axs = plt.subplots(2, 2, figsize=(12, 10))

for row, opt in enumerate(["call", "put"]):
    ylim = (0, 1) if opt == "call" else (-1, 0)

    # -- Base volatility --
    ax = axs[row, 0]
    ax.plot(S, bs_delta(S, K, T, r, sigma, opt), "b-")
    ax.set(title=f"{opt.title()} Delta vs Stock Price", ylim=ylim)

    # -- Several volatilities --
    ax = axs[row, 1]
    for v in vols:
        ax.plot(S, bs_delta(S, K, T, r, v, opt), label=f"Vol {v:.0%}")
    ax.set(title=f"{opt.title()} Delta for Different Volatilities", ylim=ylim)
    ax.legend()

for ax in axs.flat:
    ax.set(xlabel="Stock Price ($)", ylabel="Delta")
    ax.grid(True)

plt.tight_layout()
plt.show()
