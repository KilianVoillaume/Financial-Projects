import matplotlib.pyplot as plt
import numpy as np


# ----- Curve -----

def zero_curve(t, level, shape="normal"):
    """Annually compounded zero rates."""
    if shape == "flat":
        return np.full_like(t, level)
    if shape == "inverted":
        return level + 0.01 - 0.002 * t
    return level + 0.005 * np.sqrt(t)


# ----- Swap legs -----

def swap_legs(notional, fixed_rate, maturity, freq, level, shape="normal"):
    """PV of the fixed leg and of the floating leg (projected from the same curve)."""
    t = np.arange(1, int(maturity * freq) + 1) / freq
    df = (1 + zero_curve(t, level, shape)) ** -t
    fwd = (np.r_[1.0, df[:-1]] / df - 1) * freq       # simple forward over each period
    pv_fixed = notional * fixed_rate / freq * df.sum()
    pv_float = notional * (fwd / freq * df).sum()      # equals notional * (1 - last DF)
    return pv_fixed, pv_float


# ----- Scenarios -----

notional, fixed_rate, freq = 1_000_000, 0.03, 2
maturities = np.arange(1, 11)
scenarios = {"Base (3%)": 0.03, "Rates +100bp": 0.04, "Rates -50bp": 0.025}


# ----- Plot -----

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
for (name, level), color in zip(scenarios.items(), ["#3366cc", "#dc3912", "#109618"]):
    legs = np.array([swap_legs(notional, fixed_rate, m, freq, level) for m in maturities])
    ax1.plot(maturities, legs[:, 0] / 1e3, color=color, lw=2.5, label=f"{name} fixed")
    ax1.plot(maturities, legs[:, 1] / 1e3, color=color, lw=2.5, ls="--", label=f"{name} floating")
    # -- Value to the fixed-rate payer = floating leg received - fixed leg paid --
    ax2.plot(maturities, (legs[:, 1] - legs[:, 0]) / 1e3, color=color, lw=2.5, marker="o", label=name)

ax1.set(title="PV of Each Leg", xlabel="Swap Maturity (years)", ylabel="Present Value ($k)")
ax2.axhline(0, color="grey")
ax2.set(title=f"Value to the Payer of {fixed_rate:.0%} Fixed", xlabel="Swap Maturity (years)", ylabel="Swap Value ($k)")
for ax in (ax1, ax2):
    ax.grid(True, ls="--", alpha=0.7)
    ax.legend(fontsize=9)

plt.tight_layout()
plt.show()

for name, level in scenarios.items():
    fx, fl = swap_legs(notional, fixed_rate, 10, freq, level)
    print(f"{name:14s} 10y payer swap value: ${fl - fx:,.0f}")
