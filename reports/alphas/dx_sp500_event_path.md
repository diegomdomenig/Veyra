# dx_sp500_event_path

S&P 500 event path: non-merger deletions short from `known` to the trade-day close and long 42 sessions after; additions short 14 sessions after the trade day [h=42, rank].

Family D, catalogue idea F2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.1610 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year | 2.16% / 0.99% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.01 | -0.04 | -0.01 | -0.07 | -0.19 | 0.01 | -0.08 | 0.02 | 0.07 | 0.09 | 0.05 | 0.04 | -0.05 | 0.05 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.19 | -4.18% | 1.87% | 14.8% |
| 2 | 0.15 | 0.33 | 1.53% | 1.61% | 12.7% |
| 5 | 0.19 | 0.36 | 1.62% | 1.25% | 10.0% |
| 10 | 0.25 | 0.41 | 1.81% | 0.95% | 7.6% |
| 20 | 0.17 | 0.34 | 1.03% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.24 | 0.18 | 0.13 | 0.24 | 0.17 | 0.31 | 0.43 | 0.24 | 0.13 | 0.06 | 0.12 | 0.11 | 0.02 | 0.10 | 0.01 | 0.08 | -0.16 | -0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.22 | 0.98 | 0.88 |
| 2013 | 0.92 | 1.11 | 0.91 |
| 2014 | 0.45 | 0.41 | 0.19 |
| 2015 | 2.31 | -1.26 | -1.41 |
| 2016 | 0.31 | 0.33 | 0.08 |
| 2017 | 0.26 | -1.04 | -1.23 |
| 2018 | 0.37 | 0.96 | 0.78 |
| 2019 | -1.68 | 1.49 | 1.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.03 | 0.11 |
