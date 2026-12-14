# dx_sp500_event_path__h42_z

S&P 500 event path: non-merger deletions short from `known` to the trade-day close and long 42 sessions after; additions short 14 sessions after the trade day [h=42, z].

Family D, catalogue idea F2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.1610 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.52% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year | 2.38% / 1.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.00 | -0.04 | -0.01 | -0.07 | -0.16 | 0.01 | -0.05 | 0.02 | 0.07 | 0.07 | 0.04 | 0.02 | -0.04 | 0.04 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.20 | -4.27% | 1.89% | 15.0% |
| 2 | 0.29 | 0.46 | 2.86% | 1.48% | 11.7% |
| 5 | 0.30 | 0.46 | 2.52% | 1.13% | 9.0% |
| 10 | 0.24 | 0.41 | 1.71% | 0.87% | 6.9% |
| 20 | 0.08 | 0.24 | 0.48% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.29 | 0.23 | 0.19 | 0.13 | 0.24 | 0.18 | 0.31 | 0.42 | 0.25 | 0.13 | 0.05 | 0.12 | 0.10 | 0.03 | 0.11 | 0.01 | 0.09 | -0.17 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.22 | 1.11 | 1.02 |
| 2013 | 0.92 | 0.81 | 0.59 |
| 2014 | 0.45 | 0.40 | 0.17 |
| 2015 | 2.31 | -1.28 | -1.43 |
| 2016 | 0.18 | 0.74 | 0.51 |
| 2017 | 0.25 | -0.93 | -1.13 |
| 2018 | 0.38 | 0.68 | 0.51 |
| 2019 | -1.67 | 1.68 | 1.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.03 | 0.09 |
