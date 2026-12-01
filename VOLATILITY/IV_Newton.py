import numpy as np
from scipy.stats import norm


# ----- Black-Scholes -----

def bs_price(S, K, T, r, sigma, q=0.0, option_type="call"):
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    if option_type == "call":
        return S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return K * np.exp(-r * T) * norm.cdf(-d2) - S * np.exp(-q * T) * norm.cdf(-d1)


def bs_vega(S, K, T, r, sigma, q=0.0):
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return S * np.exp(-q * T) * norm.pdf(d1) * np.sqrt(T)


# ----- Implied volatility (Newton-Raphson) -----

def implied_vol(price, S, K, T, r, q=0.0, option_type="call", guess=0.3, tol=1e-8, max_iter=50, verbose=False):
    """sigma_{n+1} = sigma_n - (BS(sigma_n) - price) / vega(sigma_n)"""
    sigma = guess
    for i in range(max_iter):
        diff = bs_price(S, K, T, r, sigma, q, option_type) - price
        if verbose:
            print(f"iter {i + 1}: sigma = {sigma:.8f}, error = {diff:.2e}")
        if abs(diff) < tol:
            return sigma
        vega = bs_vega(S, K, T, r, sigma, q)
        if vega < 1e-10:
            raise RuntimeError("Vega too small, Newton step undefined. Try another starting guess.")
        sigma -= diff / vega
    raise RuntimeError("No convergence")


# ----- Example -----

if __name__ == "__main__":
    S, K, T, r, true_vol = 110, 100, 2, 0.05, 0.15

    # -- Price an option with a known vol, then recover that vol from the price --
    price = bs_price(S, K, T, r, true_vol)
    print(f"Option price with vol {true_vol:.2%}: {price:.4f}\n")
    iv = implied_vol(price, S, K, T, r, guess=0.8, verbose=True)
    print(f"\nImplied volatility: {iv:.6f}")
