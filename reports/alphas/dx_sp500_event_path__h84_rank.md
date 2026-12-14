# dx_sp500_event_path__h84_rank

S&P 500 event path: non-merger deletions short from `known` to the trade-day close and long 84 sessions after; additions short 28 sessions after the trade day [h=84, rank].

Family D, catalogue idea F2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.57% |
| daily turnover | 7.0% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year | 1.39% / 1.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.01 | -0.04 | 0.01 | -0.06 | -0.22 | 0.03 | -0.09 | 0.02 | 0.07 | 0.10 | 0.04 | 0.04 | -0.06 | 0.06 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.06 | -1.04% | 1.42% | 11.3% |
| 2 | 0.14 | 0.31 | 1.14% | 1.11% | 8.8% |
| 5 | 0.23 | 0.39 | 1.57% | 0.88% | 7.0% |
| 10 | 0.19 | 0.35 | 1.16% | 0.72% | 5.7% |
| 20 | 0.01 | 0.16 | 0.07% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.52 | 0.50 | 0.55 | 0.51 | 0.57 | 0.54 | 0.67 | 0.84 | 0.80 | 0.67 | 0.68 | 0.74 | 0.72 | 0.72 | 0.80 | 0.80 | 0.77 | 0.72 | 0.71 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 0.85 | 0.74 |
| 2013 | 0.57 | 0.92 | 0.72 |
| 2014 | 1.16 | -0.11 | -0.31 |
| 2015 | 2.11 | -1.49 | -1.64 |
| 2016 | 0.42 | 0.57 | 0.37 |
| 2017 | 0.92 | -0.51 | -0.67 |
| 2018 | -0.10 | 1.32 | 1.16 |
| 2019 | -0.81 | 1.28 | 1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.28 | 0.37 |
