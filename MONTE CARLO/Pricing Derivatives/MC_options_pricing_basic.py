import datetime
import time

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Parameters -----

S, K, vol, r = 101.15, 98.01, 0.0991, 0.01
T = ((datetime.date(2022, 3, 17) - datetime.date(2022, 1, 17)).days + 1) / 365
market_price = 3.86
N, M = 10, 10_000           # time steps, simulations
rng = np.random.default_rng(42)


# ----- Monte Carlo pricers -----

def mc_call_loop(S, K, T, r, vol, N, M):
    """Path by path, step by step. Slow, shown for comparison."""
    dt = T / N
    payoffs = np.empty(M)
    for i in range(M):
        lnS = np.log(S)
        for _ in range(N):
            lnS += (r - 0.5 * vol**2) * dt + vol * np.sqrt(dt) * rng.standard_normal()
        payoffs[i] = max(np.exp(lnS) - K, 0)
    return payoffs


def mc_call_vectorized(S, K, T, r, vol, N, M):
    """All paths at once. With GBM only S_T matters, so N = 1 gives the same result."""
    dt = T / N
    lnS_T = np.log(S) + np.sum((r - 0.5 * vol**2) * dt + vol * np.sqrt(dt) * rng.standard_normal((N, M)), axis=0)
    return np.maximum(np.exp(lnS_T) - K, 0)


def summarize(payoffs):
    """Discounted price and its standard error."""
    disc = np.exp(-r * T)
    return disc * payoffs.mean(), disc * payoffs.std(ddof=1) / np.sqrt(len(payoffs))


# ----- Run -----

d1 = (np.log(S / K) + (r + 0.5 * vol**2) * T) / (vol * np.sqrt(T))
bs = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d1 - vol * np.sqrt(T))
print(f"Black-Scholes price: {bs:.4f}")

for name, f, steps in [("Loop", mc_call_loop, N), ("Vectorized", mc_call_vectorized, N),
                       ("Single step", mc_call_vectorized, 1)]:
    start = time.perf_counter()
    C0, SE = summarize(f(S, K, T, r, vol, steps, M))
    print(f"{name:12s} {C0:.4f} +/- {SE:.4f}   ({time.perf_counter() - start:.3f}s)")


# ----- Plot: estimate distribution against market price -----

x = np.linspace(C0 - 4 * SE, C0 + 4 * SE, 400)
pdf = norm.pdf(x, C0, SE)
inner = np.abs(x - C0) <= SE

plt.fill_between(x, pdf, color="tab:blue", alpha=0.5, label="Beyond 1 SE")
plt.fill_between(x[inner], pdf[inner], color="cornflowerblue", label="Within 1 SE")
plt.axvline(C0, color="k", label=f"MC estimate {C0:.2f}")
plt.axvline(market_price, color="r", label=f"Market price {market_price:.2f}")
plt.title("Monte Carlo Call Price: Sampling Distribution of the Estimate")
plt.xlabel("Option Price")
plt.ylabel("Density")
plt.legend()
plt.show()
