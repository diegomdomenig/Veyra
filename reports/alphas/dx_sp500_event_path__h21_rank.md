# dx_sp500_event_path__h21_rank

S&P 500 event path: non-merger deletions short from `known` to the trade-day close and long 21 sessions after; additions short 7 sessions after the trade day [h=21, rank].

Family D, catalogue idea F2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.14** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 1.64% |
| daily turnover | 15.5% |
| cost-model cost a year | 7.15% |
| long leg / short leg excess return a year | 3.81% / 0.27% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.02 | -0.03 | -0.01 | -0.02 | -0.09 | 0.04 | -0.01 | 0.03 | 0.05 | 0.05 | 0.03 | -0.01 | -0.05 | 0.02 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.04 | -1.78% | 2.06% | 16.3% |
| 2 | 0.14 | 0.33 | 1.64% | 1.96% | 15.5% |
| 5 | 0.12 | 0.29 | 1.25% | 1.56% | 12.4% |
| 10 | 0.09 | 0.27 | 0.75% | 1.20% | 9.5% |
| 20 | 0.11 | 0.29 | 0.71% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.42 | 0.27 | 0.11 | 0.04 | 0.19 | 0.04 | 0.11 | 0.42 | 0.47 | 0.18 | 0.36 | 0.48 | 0.16 | -0.15 | -0.12 | -0.39 | -0.25 | -0.44 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 1.43 | 1.31 |
| 2013 | 0.99 | 0.16 | 0.01 |
| 2014 | 0.42 | 1.29 | 1.05 |
| 2015 | 1.44 | -0.82 | -1.02 |
| 2016 | 1.04 | 0.64 | 0.33 |
| 2017 | 2.24 | -1.69 | -1.97 |
| 2018 | -0.07 | -0.19 | -0.41 |
| 2019 | -1.67 | 0.76 | 0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.20 | 0.47 |
