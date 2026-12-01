import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf
from arch import arch_model


# ----- Periods -----

PERIODS = {
    "GFC": ("2008-01-01", "2009-06-30"),
    "Calm 2013-14": ("2013-01-01", "2014-12-31"),
    "COVID": ("2020-02-01", "2020-06-30"),
    "Calm 2021-22": ("2021-06-01", "2022-12-31"),
}
CRISIS = ["GFC", "COVID"]


# ----- Analysis -----

def analyze(start, end, window=21):
    """Fit GARCH(1,1) and GJR-GARCH on S&P 500 daily returns (%) and compare
    the conditional volatility with 21-day realised volatility (both annualised, %)."""
    px = yf.download("^GSPC", start=start, end=end, progress=False)["Close"].squeeze()
    ret = 100 * px.pct_change().dropna()

    garch = arch_model(ret, vol="GARCH", p=1, q=1, rescale=False).fit(disp="off")
    gjr = arch_model(ret, vol="GARCH", p=1, o=1, q=1, rescale=False).fit(disp="off")

    realized = ret.rolling(window).std() * np.sqrt(252)
    model = garch.conditional_volatility * np.sqrt(252)
    both = pd.concat([realized, model], axis=1, keys=["realized", "garch"]).dropna()
    err = both["garch"] - both["realized"]

    return {
        "ret": ret, "vol": both,
        "RMSE": np.sqrt((err**2).mean()), "MAE": err.abs().mean(),
        "Corr": both.corr().iloc[0, 1],
        "alpha": garch.params["alpha[1]"], "beta": garch.params["beta[1]"],
        "gamma": gjr.params["gamma[1]"], "gamma_p": gjr.pvalues["gamma[1]"],
    }


results = {}
for name, (start, end) in PERIODS.items():
    try:
        results[name] = analyze(start, end)
    except Exception as e:
        print(f"{name}: failed ({e})")


# ----- Plots per period -----

fig, axs = plt.subplots(len(results), 2, figsize=(16, 4 * len(results)), squeeze=False)
for row, (name, res) in zip(axs, results.items()):
    row[0].plot(res["ret"], lw=0.8)
    row[0].set(title=f"{name}: S&P 500 daily returns (%)")
    res["vol"].plot(ax=row[1])
    row[1].set(title=f"{name}: realised vs GARCH volatility (%)")
    for ax in row:
        ax.grid(True)
plt.tight_layout()
plt.show()


# ----- Summary -----

table = pd.DataFrame({k: {m: v[m] for m in ["RMSE", "MAE", "Corr", "alpha", "beta", "gamma", "gamma_p"]}
                      for k, v in results.items()}).T
table["persistence"] = table["alpha"] + table["beta"]
print(table.round(4))

# -- Crisis vs calm forecast error --
calm = [p for p in results if p not in CRISIS]
crisis = [p for p in results if p in CRISIS]
if calm and crisis:
    ratio = table.loc[crisis, "RMSE"].mean() / table.loc[calm, "RMSE"].mean()
    print(f"\nAverage RMSE in crises is {ratio:.1f}x the calm-period RMSE.")
    print("A positive, significant gamma (GJR) means negative returns raise volatility more than positive ones.")
