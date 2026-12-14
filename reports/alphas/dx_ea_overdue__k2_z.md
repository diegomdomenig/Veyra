# dx_ea_overdue__k2_z

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=2, z].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0080 / -1.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year | 0.12% / 0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.02 | 0.07 | -0.01 | -0.09 | 0.03 | 0.02 | 0.01 | 0.08 | 0.00 | -0.01 | 0.03 | -0.06 | -0.02 | 0.02 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.28 | -3.46% | 4.95% | 39.3% |
| 2 | -0.41 | 0.15 | -1.97% | 2.42% | 19.2% |
| 5 | -0.38 | 0.09 | -1.46% | 1.53% | 12.2% |
| 10 | -0.25 | 0.18 | -0.76% | 1.05% | 8.4% |
| 20 | -0.12 | 0.27 | -0.30% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.07 | 0.21 | 0.38 | 0.46 | 0.35 | 0.22 | 0.09 | 0.01 | -0.00 | 0.08 | -0.03 | -0.01 | -0.19 | -0.13 | -0.11 | -0.04 | -0.05 | -0.12 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | 0.27 | -0.15 |
| 2013 | 0.21 | -2.53 | -3.09 |
| 2014 | -0.48 | 1.27 | 0.83 |
| 2015 | 0.87 | 1.96 | 1.52 |
| 2016 | 0.21 | 0.09 | -0.20 |
| 2017 | -0.11 | -0.73 | -1.16 |
| 2018 | 1.09 | 0.63 | 0.29 |
| 2019 | 0.43 | 0.71 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.22 | 0.26 |
