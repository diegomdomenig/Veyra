# rx_stat_ll_sic

Within-SIC2 lead-lag graph on PCA residuals (top 5 leaders by corr(r_i,t, r_j,t-1)): mean of the leaders' EWMA(2) log return (propagate).

Family B, catalogue idea B3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **-0.75** |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 11.7% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year | 0.50% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | 0.00 | 0.01 | -0.08 | 0.00 | -0.13 | -0.02 | -0.07 | -0.04 | 0.06 | 0.03 | 0.06 | 0.01 | -0.03 | 0.03 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.40 | 1.11 | -8.40% | 9.61% | 76.2% |
| 2 | -2.63 | 0.76 | -3.48% | 4.23% | 33.6% |
| 5 | -1.72 | 0.59 | -2.26% | 2.78% | 22.1% |
| 10 | -1.21 | 0.53 | -1.58% | 2.02% | 16.0% |
| 20 | -0.75 | 0.57 | -0.98% | 1.47% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.22 | 0.10 | 0.08 | 0.06 | 0.01 | -0.04 | 0.02 | 0.03 | -0.01 | 0.02 | -0.01 | 0.04 | 0.06 | -0.07 | 0.04 | 0.07 | -0.09 | -0.14 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 1.06 | -0.28 |
| 2013 | 0.28 | 0.22 | -1.32 |
| 2014 | 0.17 | -0.75 | -2.24 |
| 2015 | 0.28 | 1.48 | 0.35 |
| 2016 | 0.51 | 0.26 | -0.89 |
| 2017 | 0.18 | -0.63 | -1.97 |
| 2018 | 0.88 | 1.34 | -0.04 |
| 2019 | 0.14 | 1.35 | 0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.31 | 0.31 |
