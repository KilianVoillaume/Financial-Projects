import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Parameters -----

n_names, pd_1y, n_sims = 125, 0.02, 50_000
tranches = {"Equity 0-3%": (0.00, 0.03), "Mezzanine 3-7%": (0.03, 0.07), "Senior 7-15%": (0.07, 0.15)}
correlations = np.linspace(0, 0.9, 10)
rng = np.random.default_rng(42)


# ----- Gaussian copula -----

def portfolio_losses(rho):
    """Portfolio loss fraction (zero recovery) per scenario. Conditional on the
    market factor, the number of defaults is binomial, so names need not be drawn one by one."""
    M = rng.standard_normal(n_sims)
    p_cond = norm.cdf((norm.ppf(pd_1y) - np.sqrt(rho) * M) / np.sqrt(1 - rho))
    return rng.binomial(n_names, p_cond) / n_names


def tranche_loss(L, attach, detach):
    """Share of the tranche notional lost."""
    return np.clip(L - attach, 0, detach - attach) / (detach - attach)


# ----- Expected tranche losses vs correlation -----

results = {name: [] for name in tranches}
for rho in correlations:
    L = portfolio_losses(rho)
    for name, (a, d) in tranches.items():
        results[name].append(tranche_loss(L, a, d).mean())


# ----- Plot -----

plt.figure(figsize=(10, 6))
for name, el in results.items():
    plt.plot(correlations * 100, np.array(el) * 100, "o-", lw=2, label=name)
plt.title(f"Expected Tranche Loss vs Correlation ({n_names} names, PD {pd_1y:.0%}, zero recovery)")
plt.xlabel("Asset Correlation (%)")
plt.ylabel("Expected Loss (% of tranche)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

# -- Higher correlation moves risk from the equity tranche to the senior tranches --
print("rho    " + "  ".join(f"{n:>15s}" for n in tranches))
for i, rho in enumerate(correlations):
    print(f"{rho:.1f}   " + "  ".join(f"{results[n][i]:15.2%}" for n in tranches))
