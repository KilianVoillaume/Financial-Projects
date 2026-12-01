import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
from scipy.stats import norm

st.set_page_config(page_title="Options Analyzer", layout="wide")


# ----- Black-Scholes -----

def bs_price(option_type, S, K, T, r, sigma):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    w = 1 if option_type == "Call" else -1
    return w * (S * norm.cdf(w * d1) - K * np.exp(-r * T) * norm.cdf(w * d2))


def bs_greeks(option_type, S, K, T, r, sigma):
    """Theta per day, Vega and Rho per 1% move."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    w = 1 if option_type == "Call" else -1
    disc = K * np.exp(-r * T)
    return {
        "Delta": norm.cdf(d1) - (w == -1),
        "Gamma": norm.pdf(d1) / (S * sigma * np.sqrt(T)),
        "Theta": (-S * norm.pdf(d1) * sigma / (2 * np.sqrt(T)) - w * r * disc * norm.cdf(w * d2)) / 365,
        "Vega": S * norm.pdf(d1) * np.sqrt(T) / 100,
        "Rho": w * T * disc * norm.cdf(w * d2) / 100,
    }


def intrinsic(option_type, S, K):
    return np.maximum(S - K, 0) if option_type == "Call" else np.maximum(K - S, 0)


def moneyness(option_type, S, K):
    ratio = S / K
    if 0.98 <= ratio <= 1.02:
        return "ATM"
    return "ITM" if (ratio > 1) == (option_type == "Call") else "OTM"


# ----- Scenarios -----

# -- (S, K, T in years, r in %, vol in %); ITM/OTM presets depend on call or put --
SCENARIOS = {
    "Custom": lambda opt: (100.0, 100.0, 1.0, 5.0, 20.0),
    "At-the-money": lambda opt: (100.0, 100.0, 0.25, 5.0, 20.0),
    "Deep ITM": lambda opt: (120.0 if opt == "Call" else 80.0, 100.0, 0.5, 5.0, 25.0),
    "Deep OTM": lambda opt: (90.0, 110.0, 0.25, 5.0, 30.0) if opt == "Call" else (110.0, 90.0, 0.25, 5.0, 30.0),
    "High volatility": lambda opt: (100.0, 100.0, 1.0, 5.0, 50.0),
    "Near expiry (10 days)": lambda opt: (105.0, 100.0, 0.027, 5.0, 25.0),
}


# ----- Sidebar -----

st.title("Options Analyzer")
st.caption("Black-Scholes price, Greeks and sensitivities for a European option.")

st.sidebar.markdown("**Created by** [Kilian Voillaume](https://www.linkedin.com/in/kilian-voillaume/)")
st.sidebar.header("Option Parameters")

option_type = st.sidebar.selectbox("Option Type", ["Call", "Put"])
preset = st.sidebar.selectbox("Scenario", list(SCENARIOS))
S0, K0, T0, r0, vol0 = SCENARIOS[preset](option_type)

S = st.sidebar.slider("Stock Price ($)", 50.0, 200.0, S0, 0.5)
K = st.sidebar.slider("Strike Price ($)", 50.0, 200.0, K0, 0.5)
T = st.sidebar.slider("Time to Expiration (years)", 0.01, 4.0, T0, 0.01)
r = st.sidebar.slider("Risk-Free Rate (%)", 0.0, 15.0, r0, 0.25) / 100
sigma = st.sidebar.slider("Volatility (%)", 5.0, 100.0, vol0, 1.0) / 100


# ----- Summary -----

price = bs_price(option_type, S, K, T, r, sigma)
greeks = bs_greeks(option_type, S, K, T, r, sigma)
iv = float(intrinsic(option_type, S, K))
status = moneyness(option_type, S, K)

c = st.columns(4)
c[0].metric("Option Price", f"${price:.3f}")
c[0].metric("Intrinsic Value", f"${iv:.3f}")
c[1].metric("Time Value", f"${price - iv:.3f}")
c[1].metric("Moneyness", status)
c[2].metric("Delta", f"{greeks['Delta']:.4f}")
c[2].metric("Gamma", f"{greeks['Gamma']:.6f}")
c[3].metric("Theta (per day)", f"{greeks['Theta']:.4f}")
c[3].metric("Vega (per 1% vol)", f"{greeks['Vega']:.4f}")


# ----- Sensitivity charts -----

st.header("Sensitivity Analysis")

# -- (label, x values shown, current x, function x -> price) --
sensitivities = [
    ("Stock Price ($)", np.linspace(max(20, S - 50), S + 50, 150), S,
     lambda x: bs_price(option_type, x, K, T, r, sigma)),
    ("Strike Price ($)", np.linspace(max(20, K - 50), K + 50, 150), K,
     lambda x: bs_price(option_type, S, x, T, r, sigma)),
    ("Days to Expiration", np.linspace(1, 365, 150), T * 365,
     lambda x: bs_price(option_type, S, K, x / 365, r, sigma)),
    ("Interest Rate (%)", np.linspace(0, 15, 150), r * 100,
     lambda x: bs_price(option_type, S, K, T, x / 100, sigma)),
    ("Volatility (%)", np.linspace(5, 100, 150), sigma * 100,
     lambda x: bs_price(option_type, S, K, T, r, x / 100)),
]

fig, axes = plt.subplots(2, 3, figsize=(18, 10))
for ax, (label, x, current, f) in zip(axes.flat, sensitivities):
    ax.plot(x, f(x), lw=2.5, label="Option price")
    ax.axvline(current, color="green", ls=":", lw=2, label="Current")
    if label.startswith("Stock"):
        ax.plot(x, intrinsic(option_type, x, K), "--", color="purple", alpha=0.6, label="Intrinsic value")
        ax.axvline(K, color="red", ls="--", alpha=0.6, label="Strike")
    ax.set(title=f"Effect of {label.split(' (')[0]}", xlabel=label, ylabel="Price ($)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)

# -- Current Greeks in the last panel --
ax = axes[1, 2]
bars = ax.bar(greeks.keys(), greeks.values(), color=["#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"])
ax.bar_label(bars, fmt="%.4f", fontsize=9)
ax.set(title="Current Greeks", ylabel="Value")
ax.grid(True, alpha=0.3, axis="y")

fig.suptitle(f"{option_type} Option - {status} (S = {S:.1f}, K = {K:.1f})", fontsize=16)
fig.tight_layout(rect=[0, 0, 1, 0.95])
st.pyplot(fig)


# ----- Risk at expiry (long position) -----

st.header("Long Position at Expiry")

c1, c2, c3 = st.columns(3)
if option_type == "Call":
    c1.metric("Break-even", f"${K + price:.2f}")
    c3.metric("Maximum Profit", "Unlimited")
else:
    c1.metric("Break-even", f"${K - price:.2f}")
    c3.metric("Maximum Profit", f"${K - price:.2f}")
c2.metric("Maximum Loss", f"${price:.2f}")

st.caption("For educational purposes only.")
