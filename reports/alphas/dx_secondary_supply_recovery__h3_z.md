# dx_secondary_supply_recovery__h3_z

Long for 3 sessions after a share offering becomes public (EDGAR offering / resale prospectus, no note programmes), sized by the day-0 fall against the industry [h=3, z].

Family D, catalogue idea F10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0096 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.86** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year | -0.05% / -0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.04 | -0.07 | -0.00 | 0.05 | 0.04 | -0.09 | -0.00 | 0.05 | 0.03 | 0.03 | -0.09 | 0.07 | 0.01 | 0.04 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | -0.06 | -10.20% | 9.63% | 76.4% |
| 2 | -1.65 | -0.27 | -5.72% | 4.54% | 36.0% |
| 5 | -1.30 | -0.23 | -3.31% | 2.49% | 19.7% |
| 10 | -1.06 | -0.23 | -2.20% | 1.48% | 11.8% |
| 20 | -0.86 | -0.24 | -1.58% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | 0.08 | 0.03 | 0.09 | -0.13 | -0.09 | -0.08 | -0.31 | -0.39 | 0.00 | -0.13 | -0.67 | -0.51 | -0.04 | 0.19 | 0.03 | -0.04 | -0.20 | -0.25 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | 2.03 | 1.26 |
| 2013 | 0.20 | -2.44 | -3.29 |
| 2014 | -0.37 | -1.52 | -2.19 |
| 2015 | -1.05 | -0.60 | -1.18 |
| 2016 | 2.29 | -0.08 | -0.58 |
| 2017 | 0.13 | -0.32 | -0.97 |
| 2018 | -0.82 | -0.29 | -0.81 |
| 2019 | -1.61 | 1.22 | 0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.06 | -0.14 |
