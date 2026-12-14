# dx_ea_rev_eps_concord__h40_z

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=40, z].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.39% / 0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.11 | 0.02 | 0.07 | 0.14 | 0.54 | 0.07 | 0.26 | -0.01 | -0.24 | -0.20 | -0.20 | -0.27 | 0.17 | 0.37 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.41 | -1.13% | 1.56% | 12.4% |
| 2 | -0.58 | 0.26 | -0.93% | 1.11% | 8.8% |
| 5 | -0.38 | 0.33 | -0.59% | 0.88% | 6.9% |
| 10 | -0.12 | 0.47 | -0.19% | 0.67% | 5.3% |
| 20 | 0.10 | 0.56 | 0.16% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.10 | 0.15 | 0.12 | 0.09 | 0.14 | 0.14 | 0.13 | 0.12 | 0.14 | 0.20 | 0.20 | 0.17 | 0.15 | 0.15 | 0.20 | 0.21 | 0.13 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.46 | -1.85 | -2.35 |
| 2013 | 0.20 | 0.71 | 0.12 |
| 2014 | 0.37 | 1.90 | 1.29 |
| 2015 | 0.56 | 2.87 | 2.46 |
| 2016 | 0.42 | -1.77 | -2.23 |
| 2017 | -0.27 | 1.88 | 1.36 |
| 2018 | 0.05 | 1.76 | 1.31 |
| 2019 | -0.02 | -1.13 | -1.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.10 | 0.28 |
