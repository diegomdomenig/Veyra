# dx_ea_overdue__k8_z

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=8, z].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0087 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | -0.47% / 0.91% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.02 | 0.05 | -0.02 | -0.06 | 0.03 | 0.03 | -0.00 | 0.06 | 0.02 | 0.00 | 0.04 | -0.04 | -0.02 | 0.02 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.02 | -4.12% | 3.75% | 29.8% |
| 2 | -0.54 | -0.16 | -3.22% | 2.01% | 16.0% |
| 5 | -0.48 | -0.15 | -2.38% | 1.37% | 10.9% |
| 10 | -0.30 | -0.01 | -1.29% | 0.99% | 7.8% |
| 20 | -0.12 | 0.16 | -0.40% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.02 | 0.14 | 0.25 | 0.05 | -0.07 | -0.19 | -0.02 | -0.14 | -0.23 | -0.31 | -0.20 | -0.16 | -0.29 | -0.26 | -0.24 | -0.24 | -0.29 | -0.28 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -0.03 | -0.33 |
| 2013 | -0.25 | -1.89 | -2.32 |
| 2014 | -0.59 | 0.83 | 0.51 |
| 2015 | 0.67 | 1.96 | 1.62 |
| 2016 | 0.78 | 0.02 | -0.16 |
| 2017 | 0.14 | -0.84 | -1.14 |
| 2018 | 0.82 | 0.32 | 0.08 |
| 2019 | 0.93 | 0.56 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.25 | 0.35 |
