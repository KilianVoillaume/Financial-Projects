import matplotlib.pyplot as plt
import numpy as np


# ----- Expected loss = EAD x PD x (1 - Recovery) -----

exposure = 10_000_000
pd_1y = 0.03
recoveries = np.arange(0, 0.85, 0.05)
expected_loss = exposure * pd_1y * (1 - recoveries)


# ----- Plot -----

plt.figure(figsize=(10, 6))
plt.plot(recoveries * 100, expected_loss, "o-", lw=2)
plt.title(f"Expected Loss vs Recovery Rate (exposure ${exposure / 1e6:.0f}m, PD {pd_1y:.0%})")
plt.xlabel("Recovery Rate (%)")
plt.ylabel("Expected Loss ($)")
plt.gca().yaxis.set_major_formatter(lambda y, _: f"${y:,.0f}")
plt.grid(True, ls="--", alpha=0.7)
plt.tight_layout()
plt.show()

for R, el in zip(recoveries, expected_loss):
    print(f"Recovery {R:4.0%}   expected loss ${el:,.0f}")
