import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import least_squares


# ----- Volatility parametrisation -----

# -- LMM-style caplet volatility: term structure a + b exp(-beta T) (decaying with maturity),
#    multiplied by a quadratic smile in moneyness K / F - 1 --
def model_vol(params, T, K, F):
    beta, a, b, c, d = params
    m = K / F - 1
    return (a + b * np.exp(-beta * T)) * (1 + c * m**2 + d * m)


def forward_curve(T):
    return 0.03 + 0.005 * np.sqrt(T)


# ----- Synthetic market data -----

rng = np.random.default_rng(42)
maturities = np.linspace(0.5, 10, 20)
strikes = np.linspace(0.01, 0.06, 15)
T, K = np.meshgrid(maturities, strikes, indexing="ij")
F = forward_curve(T)

true_params = (0.5, 0.2, 0.1, 8.0, -0.5)
market = np.maximum(model_vol(true_params, T, K, F) + rng.normal(0, 0.002, T.shape), 0.05)


# ----- Calibration -----

fit = least_squares(
    lambda p: (model_vol(p, T, K, F) - market).ravel(),
    x0=(0.3, 0.1, 0.1, 1.0, 0.0),
    bounds=([0.01, 0.0, 0.0, 0.0, -2.0], [3.0, 1.0, 1.0, 20.0, 2.0]),
)
model = model_vol(fit.x, T, K, F)
err = np.abs(model - market)

print("Parameters (beta, a, b, c, d)")
print("  true:      ", np.round(true_params, 4))
print("  calibrated:", np.round(fit.x, 4))
print(f"Mean abs error {err.mean():.5f}, max abs error {err.max():.5f}")


# ----- Plots -----

# -- Market and model surfaces --
fig = plt.figure(figsize=(16, 7))
for i, (Z, title) in enumerate([(market, "Market (synthetic)"), (model, "Calibrated model")], start=1):
    ax = fig.add_subplot(1, 2, i, projection="3d")
    ax.plot_surface(K, T, Z, cmap="coolwarm", alpha=0.9)
    ax.set(title=title, xlabel="Strike", ylabel="Maturity (years)", zlabel="Implied vol")
plt.tight_layout()

# -- Smile fit at four maturities --
fig, axs = plt.subplots(2, 2, figsize=(14, 10))
for ax, idx in zip(axs.flat, [0, 6, 13, -1]):
    ax.plot(strikes, market[idx], "o-", label="Market")
    ax.plot(strikes, model[idx], "s--", label="Model")
    ax.set(title=f"Maturity {maturities[idx]:.1f} years", xlabel="Strike", ylabel="Implied vol")
    ax.grid(True, alpha=0.3)
    ax.legend()
plt.tight_layout()
plt.show()
