import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Impact model -----

def impact_pct(size, depth=1000, alpha=1.5):
    """Price impact in % of price: (size / depth)^alpha. alpha > 1 makes impact convex."""
    return (size / depth) ** alpha * 100


# ----- Impact vs trade size -----

sizes = np.linspace(0, 1000, 200)
liquidity = {"Low liquidity (depth 500)": 500, "Medium (depth 1000)": 1000, "High (depth 2000)": 2000}

plt.figure(figsize=(12, 7))
for label, depth in liquidity.items():
    plt.plot(sizes, impact_pct(sizes, depth), lw=3, label=label)
plt.plot(sizes, impact_pct(sizes, 1000, alpha=1.0), "--", color="grey", label="Linear reference (depth 1000)")
plt.title("Market Impact vs Trade Size")
plt.xlabel("Trade Size (units)")
plt.ylabel("Price Impact (%)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

for s in [200, 500, 800]:
    print(f"Size {s}: " + "  ".join(f"{k.split(' (')[0]} {impact_pct(s, d):.2f}%" for k, d in liquidity.items()))


# ----- Liquidity-adjusted VaR -----

# -- Standard VaR scaled up by the cost of liquidating the position --
def lvar(position, vol=0.02, conf=0.95, horizon=1, depth=1000):
    var = position * vol * np.sqrt(horizon) * norm.ppf(conf)
    return var, var * (1 + impact_pct(position, depth) / 100)


positions = np.arange(100, 1001, 100)
var, l_var = lvar(positions)

plt.figure(figsize=(12, 6))
plt.plot(positions, l_var, "r-", lw=3, label="Liquidity-adjusted VaR")
plt.plot(positions, var, "b--", lw=2, label="Standard VaR")
plt.fill_between(positions, var, l_var, alpha=0.3, color="red", label="Liquidity add-on")
plt.title("Standard VaR vs Liquidity-Adjusted VaR")
plt.xlabel("Position Size")
plt.ylabel("Value at Risk")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
