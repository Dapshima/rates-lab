# Stop 3 - Bond pricer

## What a bond is, and what pricing means
A Treasury bill is a promise of a fixed payment, say £100, on the maturity
date. It has no coupons; it is a single future payment, a zero-coupon bond.
Its price today is that £100 discounted back to now. Pricing is always the
backward question: a bond is future money, and I want to know what it is
worth today.

## Why a path, not a single rate
If the rate were constant, the price would be face × e^(-rT), a single shrink
factor set by the rate and the time. But a Vasicek rate does not stay
constant; it wanders, taking a different value every one of the 1,260 daily
steps. There is no single r to plug in. So I discount using the whole path:
the factor is e^(-∫r dt), where ∫r dt is the accumulated rate along the path.
That integral is just the average rate along the path times the time. In
code, it is the sum of the daily rates multiplied by dt, which I accumulate
step by step as the path is simulated.

## Why average across paths
Each of the 20,000 simulated paths discounts slightly differently, so each
gives a slightly different price. Some paths ran high and discounted harder,
leaving the bond worth less; some ran low and left it worth more. The bond's
fair value is the average of all 20,000 prices. This is the risk-neutral
pricing idea in one move: today's fair price is the average discounted payoff
across all possible futures.

## Validation
Checked against Vasicek's closed-form zero-coupon bond price, an exact formula
that needs no simulation. Simulated price 80.4679 versus closed-form 80.4678,
a difference of 0.0002, agreement to four significant figures. The same habit
as every stop: never trust a simulator you have not checked against a known
answer. Predicted ballpark beforehand was about £82 (a flat 4% discount over
5 years); the true price sits a little below because the rate starts at 5% and
is pulled toward 4%, so the early years discount slightly harder.

## Why simulate at all, if the closed form gives the price
The average is exactly what the closed form already gives, for free. The
reason to simulate is the spread of those 20,000 prices. That spread is the
bond's price risk, how much its value swings as rates move, and its left tail
is the VaR and Expected Shortfall machinery from Stop 1, waiting to be pointed
at real repriced instruments instead of a fake normal. Right now the code
computes the mean and discards the other 19,999 prices; Stop 4 keeps the whole
distribution, sorts it, and reads the tail.