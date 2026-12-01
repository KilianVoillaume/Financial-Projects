import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np


# ----- Payoffs at maturity (as % of notional, x = final level / initial level) -----

def reverse_convertible(x, coupon, barrier):
    """Coupon always paid. Notional back if above the barrier, otherwise the
    investor takes the underlying's performance."""
    return np.where(x >= barrier, 1, x) + coupon


def autocallable_final(x, coupons, final_trigger, barrier):
    """Final observation only, assuming no earlier autocall:
    above trigger -> notional + all coupons (memory), between barrier and trigger -> notional,
    below barrier -> performance."""
    return np.select([x >= final_trigger, x >= barrier], [1 + sum(coupons), 1.0], default=x)


def capital_protected(x, participation, protection):
    return protection + participation * np.maximum(x - 1, 0)


# ----- Products -----

x = np.linspace(0.5, 1.5, 1000)
products = [
    ("Reverse Convertible (12% coupon, 75% barrier)", reverse_convertible(x, 0.12, 0.75), [0.75]),
    ("Autocallable at Final Observation (4 x 3.5% coupons, trigger 85%, barrier 60%)",
     autocallable_final(x, [0.035] * 4, 0.85, 0.60), [0.60, 0.85]),
    ("Capital Protected Note (90% protection, 70% participation)", capital_protected(x, 0.7, 0.9), [1.0]),
]


# ----- Plots -----

fig, axs = plt.subplots(3, 1, figsize=(12, 15))
for ax, (title, payoff, levels) in zip(axs, products):
    ax.plot(x, payoff, lw=3, label="Product")
    ax.plot(x, x, "k--", alpha=0.5, label="Underlying")
    ax.axhline(1, color="k", ls=":", alpha=0.5, label="Notional")
    for lvl in levels:
        ax.axvline(lvl, color="red", ls="--", alpha=0.6)
    # -- Shade where the product beats or lags the underlying --
    ax.fill_between(x, payoff, x, where=payoff >= x, color="green", alpha=0.15, label="Outperforms underlying")
    ax.fill_between(x, payoff, x, where=payoff < x, color="red", alpha=0.15, label="Underperforms underlying")
    ax.set(title=title, xlabel="Underlying at Maturity (% of initial)", ylabel="Payoff (% of notional)",
           xlim=(0.5, 1.5), ylim=(0.45, 1.5))
    ax.xaxis.set_major_formatter(mtick.PercentFormatter(1.0))
    ax.yaxis.set_major_formatter(mtick.PercentFormatter(1.0))
    ax.grid(True, ls="--", alpha=0.4)
    ax.legend(loc="upper left", fontsize=9)

fig.suptitle("Structured Product Payoffs at Maturity", fontsize=18)
plt.tight_layout()
plt.show()
