# dx_sp500_event_path__h21_z

S&P 500 event path: non-merger deletions short from `known` to the trade-day close and long 21 sessions after; additions short 7 sessions after the trade day [h=21, z].

Family D, catalogue idea F2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 3.17% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.63% |
| long leg / short leg excess return a year | 4.43% / 0.92% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 57% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.02 | -0.03 | -0.02 | -0.03 | -0.11 | 0.03 | -0.02 | 0.03 | 0.06 | 0.06 | 0.03 | -0.00 | -0.04 | 0.02 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.04 | -1.84% | 2.15% | 17.1% |
| 2 | 0.28 | 0.46 | 3.17% | 1.70% | 13.5% |
| 5 | 0.23 | 0.40 | 1.93% | 1.25% | 9.9% |
| 10 | 0.13 | 0.31 | 0.88% | 0.91% | 7.2% |
| 20 | 0.01 | 0.18 | 0.04% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.44 | 0.25 | 0.14 | 0.05 | 0.22 | 0.03 | 0.11 | 0.40 | 0.50 | 0.19 | 0.37 | 0.46 | 0.12 | -0.14 | -0.11 | -0.39 | -0.26 | -0.46 | -0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.32 | 1.22 |
| 2013 | 1.00 | 0.54 | 0.39 |
| 2014 | 0.42 | 1.05 | 0.82 |
| 2015 | 1.44 | -0.48 | -0.65 |
| 2016 | 0.71 | 0.84 | 0.58 |
| 2017 | 2.24 | -1.77 | -2.04 |
| 2018 | -0.07 | -0.07 | -0.28 |
| 2019 | -1.67 | 1.14 | 0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.17 | 0.46 |
