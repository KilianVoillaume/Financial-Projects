import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model -----

def bs_greeks(S, K, T, r, q, sigma, option_type="call"):
    """Black-Scholes Greeks with continuous dividend yield.
    Theta per day, Vega and Rho per 1% move."""
    sqrt_T = np.sqrt(T)
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * sqrt_T)
    d2 = d1 - sigma * sqrt_T
    w = 1 if option_type == "call" else -1
    disc_q, disc_r = np.exp(-q * T), np.exp(-r * T)

    return {
        "Delta": w * disc_q * norm.cdf(w * d1),
        "Gamma": disc_q * norm.pdf(d1) / (S * sigma * sqrt_T),
        "Theta": (-S * disc_q * norm.pdf(d1) * sigma / (2 * sqrt_T)
                  - w * r * K * disc_r * norm.cdf(w * d2)
                  + w * q * S * disc_q * norm.cdf(w * d1)) / 365,
        "Vega": S * disc_q * norm.pdf(d1) * sqrt_T / 100,
        "Rho": w * K * T * disc_r * norm.cdf(w * d2) / 100,
    }


# ----- Parameters -----

K, r, q, sigma = 100, 0.05, 0.02, 0.2
S, T = np.meshgrid(np.linspace(50, 150, 120), np.linspace(0.02, 2, 120))


# ----- Surfaces -----

# -- One figure per option type, one surface per Greek --
for opt in ["call", "put"]:
    greeks = bs_greeks(S, K, T, r, q, sigma, opt)
    fig = plt.figure(figsize=(18, 10))
    fig.suptitle(f"{opt.title()} Greeks vs Stock Price and Time to Maturity (K = {K}, vol = {sigma:.0%})")

    for i, (name, Z) in enumerate(greeks.items(), start=1):
        ax = fig.add_subplot(2, 3, i, projection="3d")
        ax.plot_surface(S, T, Z, cmap="viridis", alpha=0.9)
        ax.set(title=name, xlabel="Stock Price ($)", ylabel="Maturity (years)")

    plt.tight_layout()
    plt.show()
