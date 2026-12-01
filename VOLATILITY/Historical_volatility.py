import matplotlib.pyplot as plt
import numpy as np
import yfinance as yf


# ----- Parameters -----

tickers = ["AAPL", "MSFT", "GOOG", "AMZN", "META"]
vol_window, sharpe_window, rf = 21, 252, 0.02


# ----- Data -----

prices = yf.download(tickers, period="3y", progress=False)["Close"]
log_ret = np.log(prices).diff().dropna()


# ----- Rolling measures -----

# -- Annualised volatility over 1 month, Sharpe ratio over 1 year --
vol = log_ret.rolling(vol_window).std() * np.sqrt(252)
ann_ret = log_ret.rolling(sharpe_window).mean() * 252
ann_vol = log_ret.rolling(sharpe_window).std() * np.sqrt(252)
sharpe = (ann_ret - rf) / ann_vol


# ----- Plots -----

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)
vol.plot(ax=ax1)
ax1.set(title=f"{vol_window}-Day Historical Volatility (annualised)", ylabel="Volatility")
sharpe.plot(ax=ax2)
ax2.axhline(0, color="black", lw=0.8)
ax2.set(title=f"Rolling {sharpe_window}-Day Sharpe Ratio (rf = {rf:.0%})", ylabel="Sharpe Ratio")
for ax in (ax1, ax2):
    ax.grid(True)
plt.tight_layout()
plt.show()

print("Latest values")
print(f"{'':6s} {'Vol':>7s} {'Sharpe':>7s}")
for t in tickers:
    print(f"{t:6s} {vol[t].iloc[-1]:7.1%} {sharpe[t].iloc[-1]:7.2f}")
