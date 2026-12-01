import datetime as dt

import matplotlib.pyplot as plt
import numpy as np
import yfinance as yf


# ----- Data -----

def load_returns(tickers, days=365):
    """Daily returns over the last `days` calendar days."""
    end = dt.datetime.now()
    prices = yf.download(tickers, start=end - dt.timedelta(days=days), end=end, progress=False)["Close"]
    return prices.pct_change().dropna()


# ----- Simulation -----

def simulate_portfolio(mean, cov, weights, value0, n_sims, horizon, rng):
    """Portfolio value paths (horizon x n_sims) with correlated normal daily returns."""
    L = np.linalg.cholesky(cov)
    z = rng.standard_normal((n_sims, horizon, len(weights)))
    asset_returns = mean + z @ L.T
    port_returns = asset_returns @ weights
    return value0 * np.cumprod(1 + port_returns, axis=1).T


# ----- Run -----

if __name__ == "__main__":
    tickers = ["AAPL", "GOOGL", "AMZN", "MSFT"]
    value0, n_sims, horizon = 10_000, 200, 252
    rng = np.random.default_rng(42)

    returns = load_returns(tickers)
    weights = rng.dirichlet(np.ones(len(tickers)))
    sims = simulate_portfolio(returns.mean().values, returns.cov().values, weights, value0, n_sims, horizon, rng)

    # -- Paths with 10th / 50th / 90th percentiles --
    plt.figure(figsize=(12, 6))
    plt.plot(sims, lw=0.6, alpha=0.5)
    for q, color in [(10, "red"), (50, "blue"), (90, "red")]:
        plt.plot(np.percentile(sims, q, axis=1), color=color, lw=3, label=f"{q}th percentile")
    plt.title(f"Monte Carlo Simulation of a ${value0:,.0f} Portfolio")
    plt.xlabel("Trading Days")
    plt.ylabel("Portfolio Value ($)")
    plt.legend()
    plt.grid(True, ls="--", alpha=0.5)
    plt.tight_layout()
    plt.show()

    # -- Summary --
    final = sims[-1]
    print("Weights:", ", ".join(f"{t} {w:.1%}" for t, w in zip(tickers, weights)))
    print(f"Final value  mean {final.mean():,.0f}  median {np.median(final):,.0f}  "
          f"min {final.min():,.0f}  max {final.max():,.0f}")
    print(f"Probability of a gain: {(final > value0).mean():.1%}")
