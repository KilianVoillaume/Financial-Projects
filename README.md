# Financial Projects

Python scripts that model and visualise core concepts in derivatives, rates, credit and risk. Each folder covers one topic, contains a short PDF explanation, and is linked to an article of the [Financial Market Uncovered](https://github.com/KilianVoillaume/Financial_Market_Uncovered_Articles) series.

## Contents

| Folder | Topics |
|--------|--------|
| [OPTIONS](OPTIONS) | Payoffs, Black-Scholes Greeks in 2D and 3D, Streamlit options analyzer |
| [BLACK SCHOLES MODEL](BLACK%20SCHOLES%20MODEL) | Pricing with dividends, parameter sensitivities, price heatmaps |
| [EXOTIC OPTIONS](EXOTIC%20OPTIONS) | Asian, barrier, cliquet, digital and lookback options |
| [VOLATILITY](VOLATILITY) | Historical volatility, implied volatility (Newton), GARCH / GJR-GARCH, contango vs backwardation |
| [MONTE CARLO](MONTE%20CARLO) | Option pricing, antithetic variates, portfolio simulation, VaR / CVaR |
| [CREDIT](CREDIT) | Credit triangle, survival curves, rating migration, Vasicek loss distribution, CDO tranches |
| [INTEREST RATES](INTEREST%20RATES) | Vasicek, CIR, Hull-White, HJM forward curve, parametric caplet volatility calibration |
| [SWAPS](SWAPS) | Swap valuation under rate shifts, structured product payoffs, barrier option Greeks |
| [MARKET MICROSTRUCTURE](MARKET%20MICROSTRUCTURE) | Order book depth, market impact, liquidity-adjusted VaR |

## Running the scripts

Each script is standalone:

```bash
pip install numpy scipy pandas matplotlib seaborn yfinance arch streamlit
python "OPTIONS/Greeks/Delta_Visualization.py"
```

Most scripts use simulated data. The portfolio, historical volatility and GARCH scripts download prices from Yahoo Finance.

## References

- J. Hull, *Options, Futures, and Other Derivatives*
- P. Glasserman, *Monte Carlo Methods in Financial Engineering*
- J. Gatheral, *The Volatility Surface*
- D. Brigo and F. Mercurio, *Interest Rate Models: Theory and Practice*

---

For educational purposes only. Not investment advice.
