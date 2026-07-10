import numpy as np

rng = np.random.default_rng(42)

# 100,000 simulated daily P&Ls, GBP. Stub for a real book.
pnl = rng.normal(loc=2_000, scale=50_000, size=100_000)

# Sort worst -> best. Everything downstream depends on this.
pnl_sorted = np.sort(pnl)

# 99% VaR: walk 1% in from the worst end and read the number.
n = len(pnl_sorted)
cut = int(0.01 * n)              # index 1,000 of 100,000
var_99 = pnl_sorted[cut]

# 99% CVaR / Expected Shortfall: average of everything worse.
cvar_99 = pnl_sorted[:cut].mean()

print(f"paths            : {n:,}")
print(f"mean daily P&L   : {pnl.mean():>12,.0f}")
print(f"99% VaR          : {var_99:>12,.0f}")
print(f"99% CVaR (ES)    : {cvar_99:>12,.0f}")
print(f"worst path       : {pnl_sorted[0]:>12,.0f}")