import numpy as np

# ---- dials ----
r0, b, a, sigma = 0.05, 0.04, 0.5, 0.015
T, dt = 5.0, 1/252
n_paths = 20_000
n_steps = int(T / dt)                      # 1,260 daily steps

# ---- my predictions (computed by hand BEFORE running) ----
# predicted mean : ____
# predicted std  : ____
# half-life      : ____ years

rng = np.random.default_rng(42)

# 20,000 rates, all starting at r0, marching forward together
r = np.full(n_paths, r0)
lowest_ever = r0                            # running minimum across all paths, all times

for _ in range(n_steps):
    Z = rng.standard_normal(n_paths)        # one fresh kick per path
    r = r + a*(b - r)*dt + sigma*np.sqrt(dt)*Z
    lowest_ever = min(lowest_ever, r.min())

# ---- closed-form landmarks ----
cf_mean = b + (r0 - b)*np.exp(-a*T)
cf_std  = np.sqrt(sigma**2/(2*a) * (1 - np.exp(-2*a*T)))

print(f"simulated mean   : {r.mean():.5f}   vs closed-form {cf_mean:.5f}")
print(f"simulated std    : {r.std():.5f}   vs closed-form {cf_std:.5f}")
print(f"% paths below 0  : {(r < 0).mean()*100:.2f}%")
print(f"lowest rate ever : {lowest_ever:.5f}")
print(f"half-life        : {np.log(2)/a:.2f} years")