import matplotlib.pyplot as plt
import numpy as np


# ----- Payoff -----

def option_pnl(S, K, premium, option_type, position):
    """P&L at expiry, net of the premium paid or received."""
    intrinsic = np.maximum(S - K, 0) if option_type == "call" else np.maximum(K - S, 0)
    pnl = intrinsic - premium
    return pnl if position == "long" else -pnl


# ----- Parameters -----

S = np.linspace(50, 150, 200)
K, premium = 110, 3


# ----- Plots -----

fig, axs = plt.subplots(2, 2, figsize=(12, 8))

for row, opt in enumerate(["call", "put"]):
    breakeven = K + premium if opt == "call" else K - premium
    for col, pos in enumerate(["long", "short"]):
        ax = axs[row, col]
        ax.plot(S, option_pnl(S, K, premium, opt, pos))
        ax.axhline(0, color="grey", lw=0.8)
        ax.axvline(breakeven, ls=":", color="red", label=f"Breakeven = {breakeven}")
        ax.set(title=f"{pos.title()} {opt.title()}", xlabel="Underlying Price at Expiry ($)", ylabel="P&L ($)")
        ax.grid(True)
        ax.legend()

plt.tight_layout()
plt.show()
