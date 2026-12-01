import matplotlib.pyplot as plt
import numpy as np


# ----- Parameters -----

K = 100
vanilla_premium = 5.0
digital_premium = 2.0
digital_cash = 10.0  # fixed amount paid if S_T > K

S = np.linspace(70, 130, 1000)


# ----- Net payoffs at expiry -----

vanilla = np.maximum(S - K, 0) - vanilla_premium
digital = np.where(S > K, digital_cash, 0) - digital_premium

# -- The vanilla breaks even at K + premium, the digital is in profit as soon as S_T > K --
vanilla_be = K + vanilla_premium


# ----- Plot -----

fig, ax = plt.subplots(figsize=(12, 7))
ax.plot(S, vanilla, lw=2.5, label=f"Vanilla call (premium {vanilla_premium:.2f})")
ax.plot(S, digital, lw=2.5, label=f"Digital call (premium {digital_premium:.2f}, pays {digital_cash:.0f})")
ax.axhline(0, color="grey", alpha=0.3)
ax.axvline(K, color="red", ls="--", alpha=0.5, label=f"Strike {K}")
ax.scatter([vanilla_be], [0], s=80, zorder=5, label=f"Vanilla break-even {vanilla_be:.2f}")
ax.set(title="Net Payoff at Expiry: Digital vs Vanilla Call",
       xlabel="Underlying at Expiry", ylabel="Profit / Loss")
ax.grid(True, alpha=0.3)
ax.legend(loc="upper left")
plt.tight_layout()
plt.show()
