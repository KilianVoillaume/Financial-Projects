import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_rho(S, K, T, r, sigma, option_type="call"):
    """Price change for a 1% move in rates."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    if option_type == "call":
        return K * T * np.exp(-r * T) * norm.cdf(d2) / 100
    return -K * T * np.exp(-r * T) * norm.cdf(-d2) / 100


# ----- Parameters -----

K, T, r, sigma = 100, 0.5, 0.05, 0.2
maturities = [0.25, 0.5, 1.0, 2.0]
S = np.linspace(50, 150, 100)


# ----- Plots -----

fig, axs = plt.subplots(2, 2, figsize=(12, 10))

for col, opt in enumerate(["call", "put"]):
    # -- Base maturity --
    ax = axs[0, col]
    rho = bs_rho(S, K, T, r, sigma, opt)
    ax.plot(S, rho, "b-")
    ax.set(title=f"{opt.title()} Rho vs Stock Price",
           ylim=(0, rho.max() * 1.1) if opt == "call" else (rho.min() * 1.1, 0))

    # -- Several maturities: rho grows with time to expiry --
    ax = axs[1, col]
    for t in maturities:
        ax.plot(S, bs_rho(S, K, t, r, sigma, opt), label=f"T = {t * 12:.0f} months")
    ax.set_title(f"{opt.title()} Rho for Different Maturities")
    ax.legend()

for ax in axs.flat:
    ax.set(xlabel="Stock Price ($)", ylabel="Rho (per 1% rate)")
    ax.grid(True)

plt.tight_layout()
plt.show()
