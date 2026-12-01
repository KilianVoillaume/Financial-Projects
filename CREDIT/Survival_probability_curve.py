import matplotlib.pyplot as plt
import numpy as np


# ----- Survival probability with constant hazard rate: Q(t) = exp(-lambda t) -----

t = np.linspace(0, 10, 500)
hazards = [0.01, 0.05, 0.10]


# ----- Plot -----

plt.figure(figsize=(10, 6))
for lam in hazards:
    # -- Hazard rate is roughly spread / (1 - R): 0.05 is about 300bp with 40% recovery --
    plt.plot(t, np.exp(-lam * t), lw=2, label=f"lambda = {lam:.2f}  (~{lam * 0.6 * 1e4:.0f}bp at R = 40%)")

plt.title("Survival Probability  Q(t) = exp(-lambda t)")
plt.xlabel("Time (years)")
plt.ylabel("Survival Probability")
plt.ylim(0, 1.05)
plt.xlim(0, 10)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.show()

print("Years   " + "   ".join(f"lambda={lam:.2f}" for lam in hazards))
for year in [1, 3, 5, 10]:
    print(f"{year:5d}   " + "   ".join(f"{np.exp(-lam * year):11.4f}" for lam in hazards))
