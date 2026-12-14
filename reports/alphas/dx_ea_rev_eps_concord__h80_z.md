# dx_ea_rev_eps_concord__h80_z

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=80, z].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 22% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.55% / 0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.07 | 0.03 | 0.02 | 0.10 | 0.44 | 0.05 | 0.22 | -0.01 | -0.18 | -0.13 | -0.15 | -0.24 | 0.13 | 0.25 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.07 | -1.31% | 0.90% | 7.1% |
| 2 | -0.49 | -0.09 | -1.09% | 0.65% | 5.1% |
| 5 | -0.43 | -0.07 | -0.94% | 0.53% | 4.2% |
| 10 | -0.40 | -0.07 | -0.86% | 0.46% | 3.6% |
| 20 | -0.37 | -0.06 | -0.77% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.39 | 0.39 | 0.39 | 0.42 | 0.42 | 0.44 | 0.40 | 0.39 | 0.37 | 0.36 | 0.37 | 0.42 | 0.38 | 0.35 | 0.35 | 0.35 | 0.33 | 0.29 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | -2.38 | -2.57 |
| 2013 | 0.29 | 0.41 | -0.07 |
| 2014 | 0.33 | 2.19 | 1.72 |
| 2015 | 1.14 | 2.98 | 2.63 |
| 2016 | 0.23 | -2.12 | -2.51 |
| 2017 | 0.64 | 1.40 | 0.99 |
| 2018 | 0.66 | 1.85 | 1.49 |
| 2019 | 0.09 | -1.10 | -1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.52 | 0.62 |
