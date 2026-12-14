# dx_aday_beta_gate__w126_z

Announcement-day beta: 126-session market beta at the close before a FOMC statement, employment, CPI or PPI release session, zero otherwise (industry-neutral only) [w=126, z].

Family D, catalogue idea R5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0157 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0157 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.02% / 0.23% |
| beta to the equal-weighted market | 0.37 |
| universe coverage | 17% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.79 | 0.94 | 0.28 | -0.33 | -0.01 | 0.17 | -0.14 | -0.25 | -0.04 | -0.24 | 0.01 | 0.14 | -0.05 | 0.04 | -0.02 | 0.94 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.77 | -1.18% | 3.40% | 27.0% |
| 2 | -0.04 | 0.04 | -0.31% | 0.32% | 2.6% |
| 5 | -0.04 | 0.04 | -0.25% | 0.29% | 2.3% |
| 10 | -0.05 | 0.03 | -0.33% | 0.26% | 2.1% |
| 20 | -0.09 | -0.01 | -0.57% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.57 | -0.86 | 0.19 | -0.21 | -0.96 | -0.78 | -1.85 | -0.31 | -0.65 | 0.00 | -0.47 | -0.74 | -0.20 | -0.66 | -1.97 | -1.41 | -0.66 | -0.39 | -0.02 | -0.58 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 3.79 | 0.39 | 0.32 |
| 2013 | 1.81 | 0.97 | 0.85 |
| 2014 | 3.47 | -0.61 | -0.68 |
| 2015 | -1.14 | -1.28 | -1.36 |
| 2016 | 1.88 | 0.56 | 0.51 |
| 2017 | 0.23 | 0.36 | 0.26 |
| 2018 | -1.67 | -0.51 | -0.59 |
| 2019 | 4.05 | 0.64 | 0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.10 | 1.78 | 1.03 |
