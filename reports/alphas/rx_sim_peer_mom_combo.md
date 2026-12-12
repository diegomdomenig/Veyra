# rx_sim_peer_mom_combo

Average z of slow similarity-peer momentum: business-text and risk-text peer 6m, R&D-text peer 12-1m, pseudo-conglomerate other-industry 6m.

Family B, catalogue idea B5,B9,B10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.21 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, best half-life | 1.09 |
| **Sharpe, net of 5 bps/side** | **0.89** |
| Sharpe, net, traded one session later | 0.89 |
| Sharpe, net of the cost model ($100M) | 0.85 |
| annual return, net of 5 bps | 2.54% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 1.53% / 1.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.11 | 0.00 | 0.02 | 0.06 | 0.03 | 0.69 | 0.06 | 0.26 | 0.09 | -0.19 | -0.21 | -0.26 | -0.19 | 0.10 | 0.54 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 1.18 | 1.65% | 1.36% | 10.8% |
| 2 | 0.81 | 1.13 | 2.23% | 0.64% | 5.1% |
| 5 | 0.85 | 1.10 | 2.37% | 0.46% | 3.7% |
| 10 | 0.87 | 1.10 | 2.46% | 0.38% | 3.0% |
| 20 | 0.89 | 1.09 | 2.54% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.73 | 0.72 | 0.75 | 0.76 | 0.77 | 0.76 | 0.77 | 0.77 | 0.77 | 0.74 | 0.75 | 0.77 | 0.74 | 0.72 | 0.72 | 0.71 | 0.72 | 0.74 | 0.76 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.18 | 1.05 | 0.80 |
| 2013 | 0.64 | 2.03 | 1.81 |
| 2014 | 0.67 | 1.39 | 1.15 |
| 2015 | 1.77 | 1.82 | 1.68 |
| 2016 | 0.00 | -0.35 | -0.61 |
| 2017 | 0.62 | 1.08 | 0.86 |
| 2018 | 0.67 | 1.00 | 0.80 |
| 2019 | 0.47 | 0.43 | 0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.71 | 0.99 |
