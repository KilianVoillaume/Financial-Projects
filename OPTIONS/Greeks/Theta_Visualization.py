import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_theta(S, K, T, r, sigma, option_type="call"):
    """Theta per calendar day."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    decay = -S * norm.pdf(d1) * sigma / (2 * np.sqrt(T))
    if option_type == "call":
        carry = -r * K * np.exp(-r * T) * norm.cdf(d2)
    else:
        carry = r * K * np.exp(-r * T) * norm.cdf(-d2)
    return (decay + carry) / 365


# ----- Parameters -----

K, T, r, sigma = 100, 0.5, 0.05, 0.2
vols = [0.1, 0.2, 0.3, 0.4, 0.5]
S = np.linspace(50, 150, 100)


# ----- Plots -----

fig, axs = plt.subplots(2, 2, figsize=(12, 10))

for row, opt in enumerate(["call", "put"]):
    # -- Base volatility --
    ax = axs[row, 0]
    theta = bs_theta(S, K, T, r, sigma, opt)
    ax.plot(S, theta, "b-")
    ax.set(title=f"{opt.title()} Theta vs Stock Price",
           ylim=(theta.min() * 1.1, max(0, theta.max()) * 1.1))

    # -- Several volatilities --
    ax = axs[row, 1]
    for v in vols:
        ax.plot(S, bs_theta(S, K, T, r, v, opt), label=f"Vol {v:.0%}")
    ax.set(title=f"{opt.title()} Theta for Different Volatilities", ylim=(-0.1, 0.02))
    ax.legend()

for ax in axs.flat:
    ax.set(xlabel="Stock Price ($)", ylabel="Theta per day")
    ax.grid(True)

plt.tight_layout()
plt.show()
