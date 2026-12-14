# dx_aday_beta_gate__w504_z

Announcement-day beta: 504-session market beta at the close before a FOMC statement, employment, CPI or PPI release session, zero otherwise (industry-neutral only) [w=504, z].

Family D, catalogue idea R5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0173 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0173 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | -0.24% / 0.15% |
| beta to the equal-weighted market | 0.35 |
| universe coverage | 17% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.79 | 0.94 | 0.27 | -0.35 | 0.01 | 0.19 | -0.11 | -0.25 | -0.02 | -0.24 | -0.00 | 0.13 | -0.08 | 0.04 | -0.00 | 0.94 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.75 | -1.36% | 3.38% | 26.8% |
| 2 | -0.09 | -0.01 | -0.56% | 0.24% | 1.9% |
| 5 | -0.11 | -0.04 | -0.73% | 0.23% | 1.8% |
| 10 | -0.15 | -0.08 | -0.95% | 0.22% | 1.8% |
| 20 | -0.19 | -0.12 | -1.19% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.73 | -0.86 | 0.09 | -0.21 | -0.94 | -0.75 | -1.71 | -0.17 | -0.76 | 0.15 | -0.37 | -0.70 | -0.15 | -0.50 | -1.44 | -1.33 | -0.93 | -0.37 | 0.09 | -0.78 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 3.94 | 0.69 | 0.62 |
| 2013 | 2.20 | 0.88 | 0.77 |
| 2014 | 3.61 | -0.70 | -0.78 |
| 2015 | -0.81 | -1.06 | -1.14 |
| 2016 | 2.10 | 0.34 | 0.28 |
| 2017 | 0.66 | 0.26 | 0.17 |
| 2018 | -1.73 | -0.82 | -0.90 |
| 2019 | 3.72 | 0.44 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.02 | 1.86 | 1.54 |
