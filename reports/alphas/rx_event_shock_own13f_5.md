# rx_event_shock_own13f_5

13F common-ownership peers: mean peer shocks summed over 5 sessions, names with a shocked peer (propagate).

Family B, catalogue idea B14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year | 0.24% / 0.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 32% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.00 | -0.02 | -0.02 | -0.02 | 0.09 | 0.07 | -0.01 | 0.04 | 0.00 | -0.01 | -0.06 | -0.02 | -0.03 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.36 | 0.69 | -5.51% | 6.91% | 54.8% |
| 2 | -0.77 | 0.63 | -0.94% | 1.52% | 12.0% |
| 5 | -0.53 | 0.50 | -0.68% | 1.12% | 8.9% |
| 10 | -0.41 | 0.40 | -0.55% | 0.88% | 7.0% |
| 20 | -0.33 | 0.34 | -0.45% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.37 | 0.24 | 0.20 | 0.07 | 0.08 | 0.12 | 0.14 | 0.06 | 0.10 | 0.18 | 0.20 | -0.03 | 0.09 | 0.01 | -0.03 | -0.18 | -0.02 | -0.16 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.93 | 0.83 | 0.23 |
| 2014 | 0.42 | 0.85 | -0.01 |
| 2015 | 0.24 | -1.49 | -2.16 |
| 2016 | 0.10 | 0.13 | -0.46 |
| 2017 | 0.57 | 1.64 | 0.76 |
| 2018 | 0.16 | 1.24 | 0.50 |
| 2019 | 0.48 | -0.23 | -0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.61 | 0.59 |
