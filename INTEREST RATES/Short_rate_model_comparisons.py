import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter


# ----- Parameters -----

T, N = 10.0, 1000
dt = T / N
r0, kappa, theta, sigma = 0.03, 0.5, 0.05, 0.02
t = np.linspace(0, T, N + 1)
theta_hw = np.where(t < T / 2, 0.04, 0.06)   # time-dependent mean for Hull-White
rng = np.random.default_rng(42)


# ----- Simulation (Euler scheme, all paths at once) -----

def simulate(model, n_paths):
    r = np.empty((n_paths, N + 1))
    r[:, 0] = r0
    dW = rng.standard_normal((n_paths, N)) * np.sqrt(dt)
    for i in range(N):
        x = r[:, i]
        if model == "Vasicek":
            r[:, i + 1] = x + kappa * (theta - x) * dt + sigma * dW[:, i]
        elif model == "CIR":
            # -- Volatility scales with sqrt(r); full truncation keeps rates >= 0 --
            r[:, i + 1] = np.maximum(x + kappa * (theta - x) * dt + sigma * np.sqrt(np.maximum(x, 0)) * dW[:, i], 0)
        elif model == "Hull-White":
            r[:, i + 1] = x + kappa * (theta_hw[i] - x) * dt + sigma * dW[:, i]
    return r


MODELS = {
    "Vasicek": r"$dr = \kappa(\theta - r)dt + \sigma dW$",
    "CIR": r"$dr = \kappa(\theta - r)dt + \sigma\sqrt{r} dW$",
    "Hull-White": r"$dr = \kappa(\theta(t) - r)dt + \sigma dW$",
}
few = {m: simulate(m, 5) for m in MODELS}
many = {m: simulate(m, 2000) for m in MODELS}


# ----- Sample paths -----

fig, axs = plt.subplots(1, 3, figsize=(18, 6), sharey=True)
for ax, (name, sde) in zip(axs, MODELS.items()):
    ax.plot(t, few[name].T, alpha=0.8)
    if name == "Hull-White":
        ax.plot(t, theta_hw, "r--", label="theta(t)")
    else:
        ax.axhline(theta, color="r", ls="--", label=f"theta = {theta:.0%}")
    ax.axhline(0, color="black", alpha=0.3)
    ax.set(title=f"{name}\n{sde}", xlabel="Time (years)")
    ax.yaxis.set_major_formatter(PercentFormatter(1.0))
    ax.grid(True)
    ax.legend()
axs[0].set_ylabel("Short rate")
plt.tight_layout()


# ----- Terminal distribution -----

# -- Vasicek and Hull-White are Gaussian and can go negative, CIR cannot --
plt.figure(figsize=(12, 7))
bins = np.linspace(-0.05, 0.15, 100)
for name, r in many.items():
    plt.hist(r[:, -1], bins, density=True, alpha=0.4, label=name)
plt.axvline(0, color="black", alpha=0.3)
plt.title(f"Distribution of the Short Rate at T = {T:.0f} years")
plt.xlabel("Short rate")
plt.ylabel("Density")
plt.gca().xaxis.set_major_formatter(PercentFormatter(1.0))
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

for name, r in many.items():
    print(f"{name:10s} mean {r[:, -1].mean():.2%}  std {r[:, -1].std():.2%}  P(r < 0) {(r[:, -1] < 0).mean():.1%}")
