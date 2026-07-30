# Stop 2 - Vasicek short-rate simulator

## What I built
A Monte Carlo simulator generating 20,000 five-year futures for the short
rate under Vasicek dynamics. Each step the rate changes by a drift term
`a(b − r)dt`, the rubber-band pull toward the long-run anchor, plus a random
kick `σ√dt·Z`. Validated against Vasicek's closed-form mean, standard
deviation, and, via a z-score, the fraction of paths ending below zero.

## Validation - four runs
Two starting rates by two path counts. Every simulated statistic lands on its
closed-form target; estimates tighten toward the target as paths increase
(the 1/√N law), while the "lowest ever" figure stays an unstable anecdote.

| run | r0    | paths   | sim mean | sim std | % below 0 | lowest ever | closed-form mean/std |
|-----|-------|---------|----------|---------|-----------|-------------|----------------------|
| 1   | 0.05  | 20,000  | 0.04092  | 0.01513 | 0.30%     | −0.03804    | 0.04082 / 0.01495    |
| 2   | 0.05  | 100,000 | 0.04084  | 0.01492 | 0.32%     | −0.03338    | 0.04082 / 0.01495    |
| 3   | −0.01 | 100,000 | 0.03593  | 0.01492 | 0.82%     | −0.04633    | 0.03590 / 0.01495    |
| 4   | −0.01 | 20,000  | 0.03601  | 0.01513 | 0.86%     | −0.05766    | 0.03590 / 0.01495    |

Notes on the grid:
- Moving r0 slides the whole distribution (mean 4.08% to 3.59%, tail 0.3% to
  0.8%) but leaves the std unchanged. The starting point shifts the cloud;
  the band's geometry (σ, a, T) shapes it. r0 does not appear in the variance
  formula.
- Half-life = ln(2)/a = 1.39 years throughout, a property of `a` alone.
- The deepest "lowest ever" came from the smallest sample (run 4, −5.77%).
  The extremum is an anecdote, never committee-grade at any N.

## Why √dt (drift scales with dt, randomness with √dt)
The step change has two parts, drift and randomness. Drift scales with time
(dt) because it always pushes the same direction, toward the anchor.
Randomness scales with the square root of time (√dt) because the kicks point
different ways each step and partly cancel, so they accumulate slower than
time. The σ check confirms the size: σ is the yearly kick size, each daily
kick is σ√dt, and because variances add, 252 daily kicks stack back to
exactly σ over one year. Use plain dt instead and the year comes out 252
times too calm.

A separate point: nothing about the noise weakens over time. The day-1,260
kick is as violent as the day-1 kick. What saturates is the ensemble spread,
and that is the band's doing. Each day the dice inject fresh disagreement
(constant) while the band erases disagreement in proportion to how much
exists. Early on injection wins and the fog thickens; eventually the band
erases as fast as the dice inject, reaching equilibrium at σ/√(2a). The
five-year std sitting at 99% of that ceiling is that equilibrium,
photographed.

## Verdict - negative rates: feature in sign, bug in depth
Allowing negative rates at all is honest, not a defect. The ECB (−0.5%) and
SNB (-0.75%) sat below zero for six years (2015 to 2021), and a model
forbidding negatives could not have priced that world. My r0 = −1% run showed
the model behaving sensibly below zero; the band hauled a fully-underwater
ensemble back to +3.6%, with only 0.82% still negative at five years. Nothing
broke.

But Vasicek allows unboundedly negative rates. My tape hit −5.8% in a world
anchored at +4%, because its Gaussian kick is as strong at −4% as at +4% and
knows no floor. Reality has a soft floor: below some level, cash hoarding
breaks monetary transmission. Vasicek lacks it. That flaw is the door to CIR,
whose σ√r kick shrinks toward zero as rates fall, building in the floor
Vasicek is missing.
