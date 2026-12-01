import matplotlib.pyplot as plt
import numpy as np


# ----- Scores (qualitative, 0 to 10) -----

dimensions = ["Tightness", "Depth", "Immediacy", "Resilience"]
markets = {
    "Equities": [8, 7, 9, 6],
    "Credit": [5, 6, 4, 8],
    "Crypto": [7, 4, 8, 3],
}


# ----- Radar chart -----

angles = np.linspace(0, 2 * np.pi, len(dimensions), endpoint=False)
closed = np.append(angles, angles[0])

fig, ax = plt.subplots(figsize=(10, 8), subplot_kw={"polar": True})
for name, scores in markets.items():
    values = scores + scores[:1]
    ax.plot(closed, values, lw=2, label=name)
    ax.fill(closed, values, alpha=0.1)

ax.set_theta_offset(np.pi / 2)
ax.set_theta_direction(-1)
ax.set_xticks(angles, dimensions)
ax.set_ylim(0, 10)
ax.legend(loc="upper right", bbox_to_anchor=(1.25, 1.1))
ax.set_title("Liquidity Dimensions Across Asset Classes", y=1.1)

plt.figtext(0.02, 0.02,
            "Tightness: bid-ask spread  |  Depth: size absorbed without moving the price\n"
            "Immediacy: speed of execution  |  Resilience: speed of recovery after a shock",
            fontsize=9)
plt.tight_layout()
plt.show()
