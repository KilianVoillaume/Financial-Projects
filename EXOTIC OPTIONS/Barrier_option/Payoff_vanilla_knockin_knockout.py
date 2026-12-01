import matplotlib.pyplot as plt
import numpy as np


# ----- Parameters -----

strike, barrier, premium = 100, 80, 5
spots = np.linspace(40, 160, 500)


# ----- Payoffs -----

def plot_payoffs(min_price):
    """Net payoff of a vanilla, down-and-in and down-and-out call,
    given the lowest spot observed during the life of the option."""
    hit = min_price <= barrier
    vanilla = np.maximum(spots - strike, 0) - premium
    dead = np.full_like(spots, -premium)
    knock_in = vanilla if hit else dead
    knock_out = dead if hit else vanilla

    # -- Plot --
    plt.figure(figsize=(12, 7))
    plt.plot(spots, vanilla, "b-", lw=2, label="Vanilla call")
    plt.plot(spots, knock_in, "g--", lw=2, label="Down-and-in call")
    plt.plot(spots, knock_out, "r:", lw=2, label="Down-and-out call")
    plt.axhline(0, color="k", alpha=0.3)
    plt.axvline(strike, color="k", ls="--", alpha=0.3, label="Strike")
    plt.axvline(barrier, color="k", ls=":", alpha=0.3, label="Barrier")
    status = "hit" if hit else "not hit"
    plt.title(f"Net Payoff at Expiry (minimum spot {min_price}: barrier {status})")
    plt.xlabel("Spot at Expiry")
    plt.ylabel("Net Payoff")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()


# ----- Scenarios -----

plot_payoffs(min_price=75)  # barrier touched: knock-in alive, knock-out dead
plot_payoffs(min_price=85)  # barrier not touched: the opposite
