import matplotlib.pyplot as plt
import numpy as np


# ----- Synthetic order book -----

rng = np.random.default_rng(42)
mid, spread, tick, n_levels = 100.0, 0.10, 0.2, 20

bids = mid - spread / 2 - tick * np.arange(n_levels)
asks = mid + spread / 2 + tick * np.arange(n_levels)

# -- Thin top of book, deeper further away --
bid_vol = np.r_[50, rng.normal(500, 100, n_levels - 1).clip(50)]
ask_vol = np.r_[60, rng.normal(450, 100, n_levels - 1).clip(50)]

# -- Hidden liquidity (icebergs) as a share of the displayed size --
bid_hidden, ask_hidden = 0.6 * bid_vol, 0.5 * ask_vol


# ----- Depth chart -----

plt.figure(figsize=(14, 8))
for px, vis, hid, side, c_vis, c_hid in [
    (bids, bid_vol, bid_hidden, "Bid", "#1f77b4", "#94c5eb"),
    (asks, ask_vol, ask_hidden, "Ask", "#d62728", "#f2a5a8"),
]:
    cum_vis, cum_tot = np.cumsum(vis), np.cumsum(vis + hid)
    plt.fill_between(px, cum_vis, step="post", color=c_vis, alpha=0.7, label=f"Visible {side.lower()} depth")
    plt.fill_between(px, cum_vis, cum_tot, step="post", color=c_hid, alpha=0.7, label=f"Hidden {side.lower()} depth")

plt.axvspan(bids[0], asks[0], color="grey", alpha=0.15)
plt.title(f"Order Book Depth: narrow spread ({spread:.2f}) but thin top of book")
plt.xlabel("Price")
plt.ylabel("Cumulative Volume")
plt.legend(ncol=2)
plt.grid(True, alpha=0.3)
plt.tight_layout()


# ----- Walking the book with a large market order -----

def execute(prices, volumes, size):
    """Fill a market order level by level. Returns fills per level and the average price."""
    filled = np.minimum(volumes, np.maximum(size - np.r_[0, np.cumsum(volumes)[:-1]], 0))
    if filled.sum() < size:
        print(f"Only {filled.sum():.0f} of {size} units available on the visible book")
    used = filled > 0
    return prices[used], filled[used], np.average(prices[used], weights=filled[used])


order = 800
px, qty, avg = execute(asks, ask_vol, order)
impact = avg - asks[0]
print(f"Buy {order}: best ask {asks[0]:.2f}, average fill {avg:.2f}, "
      f"impact {impact:.2f} ({impact / asks[0]:.2%}), cost vs mid {avg - mid:.2f}")

plt.figure(figsize=(12, 6))
plt.bar(px, qty, width=tick * 0.8, color="red", alpha=0.7)
plt.axvline(asks[0], color="green", label=f"Best ask {asks[0]:.2f}")
plt.axvline(avg, color="red", ls="--", label=f"Average fill {avg:.2f}")
plt.title(f"Fills of a {order}-unit Market Buy Order")
plt.xlabel("Price")
plt.ylabel("Units Filled")
plt.legend()
plt.tight_layout()
plt.show()
