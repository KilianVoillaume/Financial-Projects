import matplotlib.pyplot as plt
import numpy as np


# ----- Credit triangle: spread = PD x (1 - R) -----

pd_annual = np.linspace(0, 0.10, 100)
recoveries = [0.20, 0.40, 0.60]


# ----- Plot -----

plt.figure(figsize=(10, 6))
for R in recoveries:
    spread_bp = pd_annual * (1 - R) * 10_000
    plt.plot(pd_annual * 100, spread_bp, lw=2.5, label=f"Recovery {R:.0%}")

plt.title("Credit Triangle: CDS Spread vs Annual Default Probability")
plt.xlabel("Annual Default Probability (%)")
plt.ylabel("CDS Spread (bp)")
plt.xlim(0, 10)
plt.ylim(0, None)
plt.grid(True, alpha=0.3, ls="--")
plt.legend()
plt.figtext(0.5, 0.01, "Spread = Default Probability x (1 - Recovery)", ha="center")
plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.show()
