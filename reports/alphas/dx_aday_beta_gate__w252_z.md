# dx_aday_beta_gate__w252_z

Announcement-day beta: 252-session market beta at the close before a FOMC statement, employment, CPI or PPI release session, zero otherwise (industry-neutral only) [w=252, z].

Family D, catalogue idea R5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0166 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0166 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | -0.01% / 0.27% |
| beta to the equal-weighted market | 0.36 |
| universe coverage | 17% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.79 | 0.95 | 0.27 | -0.33 | -0.01 | 0.17 | -0.14 | -0.25 | -0.03 | -0.23 | 0.01 | 0.14 | -0.07 | 0.05 | -0.01 | 0.95 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.79 | -1.16% | 3.39% | 26.9% |
| 2 | -0.03 | 0.04 | -0.23% | 0.27% | 2.1% |
| 5 | -0.05 | 0.03 | -0.32% | 0.25% | 2.0% |
| 10 | -0.08 | -0.00 | -0.52% | 0.24% | 1.9% |
| 20 | -0.13 | -0.05 | -0.81% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.66 | -1.01 | 0.03 | -0.22 | -0.84 | -0.85 | -1.73 | -0.27 | -0.74 | 0.04 | -0.40 | -0.67 | -0.20 | -0.61 | -1.67 | -1.35 | -0.67 | -0.36 | 0.14 | -0.68 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 3.93 | 0.49 | 0.41 |
| 2013 | 1.97 | 0.84 | 0.73 |
| 2014 | 3.41 | -0.61 | -0.69 |
| 2015 | -1.32 | -1.17 | -1.25 |
| 2016 | 2.20 | 0.52 | 0.47 |
| 2017 | 0.32 | 0.38 | 0.28 |
| 2018 | -1.46 | -0.55 | -0.63 |
| 2019 | 4.10 | 0.63 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.06 | 1.87 | 1.28 |
