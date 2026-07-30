""" import numpy as np

# --- a single-rate T-bill, to sanity-check discounting ---
face = 100
r_const = 0.04
T = 0.5

price = face * np.exp(-r_const * T)
print(f"6-month bill, r=4% constant : {price:.4f}")   # expect ~98.02 """

import numpy as np

# ---- dials (same as stop 2) ----
r0, b, a, sigma = 0.05, 0.04, 0.5, 0.015
T, dt = 5.0, 1/252
n_paths = 20_000
n_steps = int(T / dt)
face = 100

rng = np.random.default_rng(42)

# ---- simulate paths, accumulating the integral as we go ----
r = np.full(n_paths, r0)
integral = np.zeros(n_paths)          # running sum of rate*dt for each path

for _ in range(n_steps):
    integral += r * dt                # add today's contribution BEFORE stepping
    Z = rng.standard_normal(n_paths)
    r = r + a*(b - r)*dt + sigma*np.sqrt(dt)*Z

# ---- each path's price, then average across paths ----
discount = np.exp(-integral)          # e^(-∫r dt), one per path
prices = face * discount              # 20,000 slightly different prices
sim_price = prices.mean()             # the bond's fair value

# ---- closed-form Vasicek bond price (the landmark) ----
B = (1 - np.exp(-a*T)) / a
A = np.exp((b - sigma**2/(2*a**2)) * (B - T) - (sigma**2)/(4*a) * B**2)
cf_price = face * A * np.exp(-B * r0)

print(f"simulated price : {sim_price:.4f}")
print(f"closed-form     : {cf_price:.4f}")
print(f"difference      : {abs(sim_price-cf_price):.4f}")