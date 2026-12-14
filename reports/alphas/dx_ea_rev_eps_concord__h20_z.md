# dx_ea_rev_eps_concord__h20_z

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=20, z].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0075 / 2.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | -0.36% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.06 | 0.04 | 0.00 | 0.06 | 0.36 | 0.04 | 0.17 | 0.03 | -0.15 | -0.10 | -0.13 | -0.19 | 0.09 | 0.16 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.09 | -2.52% | 2.55% | 20.3% |
| 2 | -0.80 | -0.14 | -2.47% | 1.80% | 14.3% |
| 5 | -0.66 | -0.11 | -1.94% | 1.38% | 10.9% |
| 10 | -0.49 | -0.03 | -1.31% | 0.99% | 7.8% |
| 20 | -0.31 | 0.08 | -0.74% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.04 | 0.03 | 0.12 | 0.15 | 0.21 | 0.24 | 0.18 | 0.12 | 0.01 | -0.02 | 0.05 | 0.09 | 0.02 | 0.03 | 0.01 | 0.01 | -0.00 | -0.14 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | -1.47 | -1.67 |
| 2013 | 0.01 | 0.78 | 0.04 |
| 2014 | 0.07 | 1.39 | 0.64 |
| 2015 | -0.23 | 2.72 | 2.25 |
| 2016 | 0.62 | -1.51 | -2.07 |
| 2017 | -0.46 | 1.96 | 1.29 |
| 2018 | -0.09 | 1.70 | 1.14 |
| 2019 | 0.42 | -1.04 | -1.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.01 | 0.22 |
