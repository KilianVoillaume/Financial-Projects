import numpy as np
from scipy.stats import norm


# ----- Pricing -----

def black_scholes(S, K, T, r, sigma, q=0.0, option_type="call"):
    """European option price with continuous dividend yield q."""
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    if option_type == "call":
        return S * np.exp(-q * T) * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    if option_type == "put":
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * np.exp(-q * T) * norm.cdf(-d1)
    raise ValueError("option_type must be 'call' or 'put'")


# ----- Checks -----

if __name__ == "__main__":
    S, K, T, r, sigma, q = 100.0, 110.0, 1.0, 0.05, 0.2, 0.02
    call = black_scholes(S, K, T, r, sigma, q, "call")
    put = black_scholes(S, K, T, r, sigma, q, "put")

    # -- Put-call parity: C - P = S e^(-qT) - K e^(-rT) --
    parity_gap = (call - put) - (S * np.exp(-q * T) - K * np.exp(-r * T))

    # -- Reference value from Hull (Example 15.6): S=42, K=40, T=0.5, r=10%, vol=20% --
    hull_call = black_scholes(42, 40, 0.5, 0.10, 0.2)

    print(f"Call: {call:.4f}   Put: {put:.4f}")
    print(f"Put-call parity error: {parity_gap:.2e}")
    print(f"Hull example call: {hull_call:.4f} (expected 4.76)")
