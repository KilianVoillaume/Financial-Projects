import datetime

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Parameters -----

S, K, vol, r = 101.15, 98.01, 0.0991, 0.015
T = ((datetime.date(2022, 3, 17) - datetime.date(2022, 1, 17)).days + 1) / 365
market_price = 3.86
M = 1_000
rng = np.random.default_rng(42)


# ----- Pricing -----

def terminal_price(z):
    return S * np.exp((r - 0.5 * vol**2) * T + vol * np.sqrt(T) * z)


def price_and_se(payoffs):
    disc = np.exp(-r * T)
    return disc * payoffs.mean(), disc * payoffs.std(ddof=1) / np.sqrt(len(payoffs))


# -- Plain Monte Carlo: M independent draws --
z = rng.standard_normal(M)
C_plain, SE_plain = price_and_se(np.maximum(terminal_price(z) - K, 0))

# -- Antithetic variates: average the payoffs of z and -z, which are negatively correlated --
z = rng.standard_normal(M)
pair_payoff = 0.5 * (np.maximum(terminal_price(z) - K, 0) + np.maximum(terminal_price(-z) - K, 0))
C_anti, SE_anti = price_and_se(pair_payoff)

print(f"Plain MC:   {C_plain:.4f} +/- {SE_plain:.4f}")
print(f"Antithetic: {C_anti:.4f} +/- {SE_anti:.4f}")
print(f"Standard error reduced by {1 - SE_anti / SE_plain:.0%}")


# ----- Plot -----

for C, SE, color, label in [(C_plain, SE_plain, "tab:green", "Plain MC"),
                            (C_anti, SE_anti, "tab:blue", "Antithetic")]:
    x = np.linspace(C - 4 * SE, C + 4 * SE, 400)
    plt.fill_between(x, norm.pdf(x, C, SE), alpha=0.35, color=color, label=f"{label}: {C:.2f} +/- {SE:.3f}")

plt.axvline(market_price, color="r", label=f"Market price {market_price:.2f}")
plt.title("Antithetic Variates Narrow the Monte Carlo Estimate")
plt.xlabel("Option Price")
plt.ylabel("Density")
plt.legend()
plt.show()
