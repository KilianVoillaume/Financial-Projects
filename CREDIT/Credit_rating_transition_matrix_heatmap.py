import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


# ----- Transition matrix -----

# -- Illustrative 1-year matrix: diagonal dominance, moves mostly to adjacent ratings,
#    slight downgrade bias, Default is absorbing --
ratings = ["AAA", "AA", "A", "BBB", "BB", "B", "CCC", "Default"]
M = np.array([
    [0.9045, 0.0850, 0.0070, 0.0025, 0.0007, 0.0002, 0.0001, 0.0000],
    [0.0084, 0.9120, 0.0684, 0.0075, 0.0022, 0.0010, 0.0003, 0.0002],
    [0.0007, 0.0230, 0.9140, 0.0520, 0.0070, 0.0023, 0.0007, 0.0003],
    [0.0002, 0.0035, 0.0550, 0.8860, 0.0420, 0.0098, 0.0025, 0.0010],
    [0.0001, 0.0008, 0.0055, 0.0720, 0.8330, 0.0740, 0.0110, 0.0036],
    [0.0000, 0.0003, 0.0015, 0.0068, 0.0790, 0.8370, 0.0650, 0.0104],
    [0.0000, 0.0001, 0.0005, 0.0022, 0.0098, 0.0760, 0.8264, 0.0850],
    [0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000, 1.0000],
])
M = M / M.sum(axis=1, keepdims=True)  # rows sum to 1 exactly
df = pd.DataFrame(M, index=ratings, columns=ratings)


# ----- Heatmap -----

# -- Colour scale capped at 15% so off-diagonal moves stay visible --
fig, ax = plt.subplots(figsize=(12, 10))
sns.heatmap(df, annot=True, fmt=".1%", cmap="Blues", vmin=0, vmax=0.15, linewidths=0.8,
            cbar_kws={"label": "Transition probability"}, ax=ax)
for i in range(len(ratings)):
    ax.add_patch(plt.Rectangle((i, i), 1, 1, fill=False, edgecolor="darkorange", lw=2))

ax.set(title="1-Year Credit Rating Transition Matrix", xlabel="Rating in 1 Year", ylabel="Current Rating")
plt.tight_layout()
plt.show()


# ----- Multi-year default probabilities -----

# -- Cumulative PD over n years = last column of M^n --
for n in [1, 5, 10]:
    pd_n = np.linalg.matrix_power(M, n)[:-1, -1]
    print(f"{n:2d}-year PD: " + "  ".join(f"{r} {p:.2%}" for r, p in zip(ratings, pd_n)))
