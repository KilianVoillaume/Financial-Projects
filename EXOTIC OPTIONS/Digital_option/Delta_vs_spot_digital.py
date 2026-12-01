import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


# ----- Model (cash-or-nothing call paying 1) -----

def d2(S, K, T, r, sigma):
    return (np.log(S / K) + (r - 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))


def digital_price(S, K, T, r, sigma):
    return np.exp(-r * T) * norm.cdf(d2(S, K, T, r, sigma))


def digital_delta(S, K, T, r, sigma):
    return np.exp(-r * T) * norm.pdf(d2(S, K, T, r, sigma)) / (S * sigma * np.sqrt(T))


# ----- Parameters -----

K, r, sigma = 100, 0.05, 0.2
rng = np.random.default_rng(42)


# ----- Delta vs spot as expiry approaches -----

spots = np.linspace(95, 105, 1000)
plt.figure(figsize=(12, 7))
for days in [30, 7, 1, 0.5, 0.1]:
    plt.plot(spots, digital_delta(spots, K, days / 365, r, sigma), label=f"{days} days to expiry")
plt.axvline(K, color="grey", ls="--", alpha=0.7)
plt.title("Digital Call Delta vs Spot: the delta spikes at the strike near expiry")
plt.xlabel("Spot")
plt.ylabel("Delta")
plt.legend()
plt.grid(True, alpha=0.3)


# ----- Simulated paths over the last 30 days -----

# -- Three paths starting just below the strike --
days_left = np.linspace(30, 0.01, 50)
t_left = days_left / 365
dt = -np.diff(t_left)
z = rng.standard_normal((3, len(dt)))
log_moves = (r - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * z
S = 99.5 * np.exp(np.hstack([np.zeros((3, 1)), np.cumsum(log_moves, axis=1)]))

fig, axs = plt.subplots(3, 1, figsize=(12, 10), sharex=True)
for i in range(3):
    axs[0].plot(days_left, S[i], label=f"Path {i + 1}")
    axs[1].plot(days_left, digital_delta(S[i], K, t_left, r, sigma))
    axs[2].plot(days_left, digital_price(S[i], K, t_left, r, sigma))
axs[0].axhline(K, color="red", ls="--", alpha=0.7, label="Strike")
axs[0].legend()
for ax, title in zip(axs, ["Spot", "Delta", "Price"]):
    ax.set(title=title)
    ax.grid(True, alpha=0.3)
axs[2].set_xlabel("Days to Expiry")
axs[2].invert_xaxis()
plt.tight_layout()


# ----- Delta in a narrow band around the strike, half a day before expiry -----

T_short = 0.5 / 365
fine = np.linspace(99.5, 100.5, 1000)
plt.figure(figsize=(12, 6))
plt.plot(fine, digital_delta(fine, K, T_short, r, sigma))
for s in [99.95, 100.05]:
    d = digital_delta(s, K, T_short, r, sigma)
    plt.scatter(s, d, color="red")
    plt.annotate(f"S = {s}, delta = {d:.2f}", (s, d), xytext=(10, -20), textcoords="offset points")
plt.axvline(K, color="red", ls="--", alpha=0.7)
plt.title("Digital Delta Near the Strike (0.5 day to expiry): hedging becomes impractical")
plt.xlabel("Spot")
plt.ylabel("Delta")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
