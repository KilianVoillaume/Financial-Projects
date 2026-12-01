import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# ----- Synthetic market -----

# -- First half of the year in contango (futures above spot, calm market),
#    second half in backwardation (futures below spot, stressed market) --
rng = np.random.default_rng(42)
days = 364
half = days // 2
dates = pd.date_range("2024-01-01", periods=days)

spot = np.maximum(100 + np.cumsum(rng.normal(0.02, 1.5, days)), 50)
regime = np.where(np.arange(days) < half, "Contango", "Backwardation")
contango = regime == "Contango"

df = pd.DataFrame({"Spot": spot, "Regime": regime}, index=dates)
for m in [1, 3, 6]:
    basis = np.where(contango, 2.0 * m, -1.5 * m) * (1 + rng.normal(0, 0.1, days))
    df[f"{m}M"] = spot + basis
df["Vol"] = np.where(contango, rng.normal(10, 2, days), rng.normal(20, 5, days))


# ----- Plots -----

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

ax1.plot(df.index, df["Spot"], lw=2, label="Spot")
for m, ls in [(1, "--"), (3, "-."), (6, ":")]:
    ax1.plot(df.index, df[f"{m}M"], ls=ls, label=f"{m}-month future")
ax1.set(title="Spot and Futures: Contango then Backwardation", ylabel="Price")

ax2.plot(df.index, df["Vol"], color="purple", label="Volatility")
ax2.set(title="Volatility by Regime", ylabel="Volatility (%)")

for ax in (ax1, ax2):
    ax.axvspan(dates[0], dates[half], color="green", alpha=0.08)
    ax.axvspan(dates[half], dates[-1], color="red", alpha=0.08)
    ax.axvline(dates[half], color="red", alpha=0.4)
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")

plt.tight_layout()
plt.show()


# ----- Statistics -----

summary = df.assign(Basis_6M=df["6M"] - df["Spot"]).groupby("Regime")[["Vol", "Basis_6M"]].agg(["mean", "min", "max"])
print(summary.round(2))
