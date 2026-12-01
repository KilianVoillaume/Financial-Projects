import matplotlib.pyplot as plt
import numpy as np


# ----- Grids -----

dt, t_max = 0.01, 5.0
tau = np.linspace(0, 10, 101)     # time to maturity, Musiela parametrisation
d_tau = tau[1] - tau[0]
n_steps = int(t_max / dt)
rng = np.random.default_rng(42)


# ----- Initial curve and volatility structures -----

def nelson_siegel(x, b0=0.03, b1=-0.02, b2=0.01, lam=0.5):
    return b0 + b1 * np.exp(-lam * x) + b2 * lam * x * np.exp(-lam * x)


# -- Each structure returns one or more factor loadings sigma_k(tau) --
VOLS = {
    "Constant": lambda x: [0.01 * np.ones_like(x)],
    "Humped": lambda x: [0.1 * np.exp(-0.3 * x) * (1 - np.exp(-2.0 * x))],
    "Two-factor": lambda x: [0.01 * np.exp(-0.5 * x), 0.015 * np.exp(-0.1 * x)],
}


# ----- HJM simulation -----

def simulate_hjm(vol_name):
    """Forward curve f(t, t + tau) on the tau grid, for each time step.
    No-arbitrage drift: sum_k sigma_k(tau) * integral_0^tau sigma_k(u) du, plus the
    df/dtau term from moving along the curve as time passes (Musiela)."""
    loadings = VOLS[vol_name](tau)
    drift = sum(s * np.cumsum(s) * d_tau for s in loadings)

    f = np.empty((n_steps + 1, len(tau)))
    f[0] = nelson_siegel(tau)
    for i in range(n_steps):
        slope = np.gradient(f[i], d_tau)
        shocks = sum(s * rng.standard_normal() * np.sqrt(dt) for s in loadings)
        f[i + 1] = f[i] + (drift + slope) * dt + shocks
    return f


curves = {name: simulate_hjm(name) for name in VOLS}
t_grid = np.arange(n_steps + 1) * dt


# ----- Plots -----

# -- Surface for the constant-volatility case --
f = curves["Constant"]
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(projection="3d")
T_mesh, Tau_mesh = np.meshgrid(t_grid, tau, indexing="ij")
ax.plot_surface(T_mesh, Tau_mesh, f, cmap="coolwarm")
ax.set(title="HJM Forward Curve Evolution (constant volatility)",
       xlabel="Time t", ylabel="Time to maturity", zlabel="Forward rate")

# -- Snapshots of the curve over time --
plt.figure(figsize=(10, 6))
for idx in np.linspace(0, n_steps, 5).astype(int):
    plt.plot(tau, f[idx], label=f"t = {t_grid[idx]:.2f}")
plt.title("Forward Curve at Different Dates (constant volatility)")
plt.xlabel("Time to maturity (years)")
plt.ylabel("Forward rate")
plt.legend()
plt.grid(True)

# -- Final curve under each volatility structure --
plt.figure(figsize=(10, 6))
plt.plot(tau, nelson_siegel(tau), "k--", label="Initial curve")
for name, f in curves.items():
    plt.plot(tau, f[-1], label=f"{name} vol")
plt.title(f"Forward Curve at t = {t_max:.0f} under Different Volatility Structures")
plt.xlabel("Time to maturity (years)")
plt.ylabel("Forward rate")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
