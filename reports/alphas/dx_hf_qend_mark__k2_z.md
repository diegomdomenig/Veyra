# dx_hf_qend_mark__k2_z

Quarter-end marking: hedge-fund (Form ADV) share of market cap x illiquidity percentile, long over the last 2 session(s) of the quarter, short over the first 2 of the next; zero on other days [k=2, z].

Family D, catalogue idea O1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -2.23 |
| IC t-stat (Newey-West, 10 lags) | -1.82 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0069 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | -0.63 |
| **Sharpe, net of 5 bps/side** | **-0.92** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | -4.41% |
| daily turnover | 9.1% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year | -0.65% / -2.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | -0.07 | 0.07 | -0.06 | 0.01 | -0.11 | 0.06 | -0.06 | -0.02 | 0.04 | 0.05 | 0.08 | 0.02 | -0.04 | 0.03 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | -0.04 | -0.86% | 0.82% | 6.5% |
| 2 | -1.24 | -0.54 | -2.51% | 1.17% | 9.3% |
| 5 | -1.20 | -0.64 | -3.05% | 1.17% | 9.3% |
| 10 | -1.04 | -0.64 | -3.64% | 1.14% | 9.1% |
| 20 | -0.92 | -0.63 | -4.41% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.14 | 0.39 | 0.30 | 0.37 | 0.56 | 0.22 | 0.08 | -0.04 | -0.61 | -0.64 | 0.00 | 0.62 | 0.05 | 0.16 | 0.52 | -0.61 | -0.64 | 0.33 | 0.66 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.56 | 1.15 | 0.67 |
| 2013 | -0.72 | -1.23 | -1.55 |
| 2014 | 0.61 | -1.11 | -1.34 |
| 2015 | 0.61 | -0.49 | -0.72 |
| 2016 | -1.16 | -0.70 | -1.02 |
| 2017 | -0.64 | -0.62 | -0.99 |
| 2018 | -0.38 | -0.46 | -0.72 |
| 2019 | -3.68 | -0.98 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.86 | 0.20 | -0.47 |
