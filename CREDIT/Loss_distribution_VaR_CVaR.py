import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Portfolio default model (one-factor Vasicek) -----

# -- Each obligor defaults if  sqrt(rho) * M + sqrt(1 - rho) * e  < N^-1(PD).
#    Correlation through the common factor M gives the fat right tail of credit losses. --
n_names, pd_1y, rho, lgd = 200, 0.02, 0.15, 0.6
n_sims, conf = 100_000, 0.99
rng = np.random.default_rng(42)

threshold = norm.ppf(pd_1y)
M = rng.standard_normal(n_sims)
p_cond = norm.cdf((threshold - np.sqrt(rho) * M) / np.sqrt(1 - rho))  # PD given the factor
defaults = rng.binomial(n_names, p_cond)
loss = defaults / n_names * lgd  # loss as a fraction of the portfolio


# ----- Risk measures -----

var = np.quantile(loss, conf)
cvar = loss[loss >= var].mean()
el = loss.mean()


# ----- Plot -----

plt.figure(figsize=(12, 7))
plt.hist(loss, bins=np.arange(0, loss.max() + 0.003, 0.003), density=True, alpha=0.7)
plt.axvline(el, color="black", ls=":", lw=2, label=f"Expected loss {el:.2%}")
plt.axvline(var, color="red", ls="--", lw=2, label=f"{conf:.0%} VaR {var:.2%}")
plt.axvline(cvar, color="darkred", lw=2, label=f"{conf:.0%} CVaR {cvar:.2%}")
plt.title(f"Credit Portfolio Loss Distribution ({n_names} names, PD {pd_1y:.0%}, correlation {rho:.0%})")
plt.xlabel("Portfolio Loss")
plt.ylabel("Density")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print(f"Expected loss: {el:.2%}   VaR: {var:.2%}   CVaR: {cvar:.2%}")
print(f"Unexpected loss (VaR - EL), the economic capital: {var - el:.2%}")
