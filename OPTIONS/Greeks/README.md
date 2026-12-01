# Option Greeks

One script per Greek, using the Black-Scholes closed forms. Each plots calls and puts against the spot, for several volatilities or maturities.

| Script | Description |
|--------|-------------|
| `Delta_Visualization.py` | Delta for calls and puts, effect of volatility |
| `Gamma_Visualization.py` | Gamma peak at the money and how volatility spreads it |
| `Theta_Visualization.py` | Daily time decay for calls and puts |
| `Vega_Visualization.py` | Vega against spot, volatility and maturity |
| `Rho_Visualization.py` | Rho for calls and puts across maturities |

Conventions: theta per calendar day, vega and rho per 1% move.

`Greeks-Explanation.pdf` covers the theory.

---

For educational purposes only. Not investment advice.
