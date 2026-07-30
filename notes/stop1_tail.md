# Stop 1 — Tail machinery (VaR / Expected Shortfall)

## What I built
Sort 100k simulated P&Ls, walk 1% in → VaR. Average everything past the fence → ES. No library functions — counting.

## Validation
Counted VaR −115,175 vs closed-form μ−2.326σ = −114,300 (0.8%).
ES −132,375 vs μ−2.665σ (0.9%). Worst path ≈ −4.4σ, matching the expected extreme of 100k normal draws. Three depths of tail, three landmarks, all hit.

## Seed stability (Q2)
42 → 7: tail stats moved <1%, worst path 2.6%, mean 8%.
ES stablest (averages 1,000 samples). Extremum never committee-grade at any N. Error shrinks as 1/√N — 10× precision costs 100× paths.

## The normality critique (Q3)
Normal's worst-in-400-years ≈ 4.4σ. Real fixed income: 8–10σ within a decade (gilts '22, USTs Mar '20). Normal-based ES is **too optimistic** — the dangerous direction.

## Why Vasicek next
Two separate problems: wrong tail *shape* (A) and no *mechanism* (B). Vasicek fixes B, not A — its increments are Gaussian. Its value: a chassis. Fat tails, jumps, stochastic vol become *installable*; and P&L gets *causes* (attribution), which assumed distributions can never give. s