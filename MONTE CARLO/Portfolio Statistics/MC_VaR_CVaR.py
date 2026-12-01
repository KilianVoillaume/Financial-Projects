import datetime as dt

import matplotlib.pyplot as plt
import numpy as np
import yfinance as yf


# ----- Data -----

def load_returns(tickers, days=365):
    end = dt.datetime.now()
    prices = yf.download(tickers, start=end - dt.timedelta(days=days), end=end, progress=False)["Close"]
    return prices.pct_change().dropna()


# ----- Risk measures -----

def var_cvar(x, alpha=0.05):
    """VaR = alpha-quantile of the outcomes, CVaR = average of outcomes below it."""
    var = np.quantile(x, alpha)
    return var, x[x <= var].mean()


# ----- Simulation -----

def simulate_portfolio(mean, cov, weights, value0, n_sims, horizon, rng):
    # -- Clip negative eigenvalues if the sample covariance is not positive definite --
    eigval, eigvec = np.linalg.eigh(cov)
    cov = eigvec @ np.diag(np.maximum(eigval, 1e-12)) @ eigvec.T
    L = np.linalg.cholesky(cov)

    z = rng.standard_normal((n_sims, horizon, len(weights)))
    port_returns = (mean + z @ L.T) @ weights
    return value0 * np.cumprod(1 + port_returns, axis=1).T


# ----- Run -----

if __name__ == "__main__":
    tickers = ["AAPL", "GOOGL", "AMZN", "MSFT"]
    value0, n_sims, horizon, alpha = 10_000, 1_000, 252, 0.05
    rng = np.random.default_rng(42)

    returns = load_returns(tickers)
    weights = rng.dirichlet(np.ones(len(tickers)))
    sims = simulate_portfolio(returns.mean().values, returns.cov().values, weights, value0, n_sims, horizon, rng)

    final = sims[-1]
    ret = final / value0 - 1
    var_r, cvar_r = var_cvar(ret, alpha)
    var_v, cvar_v = var_cvar(final, alpha)

    print(f"1-year VaR {1 - alpha:.0%}:  {var_r:.2%}  (${var_r * value0:,.0f})")
    print(f"1-year CVaR {1 - alpha:.0%}: {cvar_r:.2%}  (${cvar_r * value0:,.0f})")

    # -- Distributions of return and final value --
    fig, axs = plt.subplots(1, 2, figsize=(13, 6))
    for ax, x, (v, c), fmt, title in [
        (axs[0], ret, (var_r, cvar_r), "{:.2%}", "Portfolio Return"),
        (axs[1], final, (var_v, cvar_v), "${:,.0f}", "Portfolio Value"),
    ]:
        ax.hist(x, bins=50, alpha=0.6)
        ax.axvline(v, color="red", ls="--", lw=2, label=f"VaR: {fmt.format(v)}")
        ax.axvline(c, color="green", ls="--", lw=2, label=f"CVaR: {fmt.format(c)}")
        ax.set(title=f"{title} Distribution (1 year)", xlabel=title, ylabel="Frequency")
        ax.legend()
    plt.tight_layout()

    # -- Paths against VaR and CVaR levels --
    plt.figure(figsize=(14, 8))
    plt.plot(sims[:, :200], alpha=0.3)
    plt.axhline(var_v, color="red", ls="--", lw=2, label=f"VaR: ${var_v:,.0f}")
    plt.axhline(cvar_v, color="green", ls="--", lw=2, label=f"CVaR: ${cvar_v:,.0f}")
    plt.axhline(value0, color="black", ls="--", lw=2, label="Initial value")
    plt.title("Simulated Portfolio Paths")
    plt.xlabel("Days")
    plt.ylabel("Portfolio Value ($)")
    plt.legend()
    plt.show()
