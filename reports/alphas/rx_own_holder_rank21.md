# rx_own_holder_rank21

13F holders (active filers): ownership-weighted mean of the holders' cross-holder rank of 21-session portfolio return.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.76 |
| **Sharpe, net of 5 bps/side** | **0.36** |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year | 0.98% / 1.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.20 | -0.01 | 0.07 | 0.04 | -0.06 | 0.47 | 0.22 | 0.15 | 0.12 | -0.13 | -0.22 | -0.19 | -0.19 | 0.09 | 0.33 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.45 | -3.00% | 3.89% | 30.9% |
| 2 | -0.43 | 0.40 | -1.07% | 1.80% | 14.3% |
| 5 | -0.10 | 0.51 | -0.26% | 1.29% | 10.3% |
| 10 | 0.16 | 0.66 | 0.41% | 1.02% | 8.1% |
| 20 | 0.36 | 0.76 | 0.96% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.22 | 0.22 | 0.18 | 0.17 | 0.15 | 0.12 | 0.19 | 0.19 | 0.20 | 0.24 | 0.24 | 0.31 | 0.34 | 0.33 | 0.30 | 0.25 | 0.29 | 0.29 | 0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | -0.51 | -1.01 |
| 2013 | 0.55 | 1.49 | 1.08 |
| 2014 | 0.66 | 1.57 | 1.17 |
| 2015 | 0.53 | 1.20 | 0.85 |
| 2016 | -0.48 | -0.31 | -0.68 |
| 2017 | -0.27 | 0.96 | 0.50 |
| 2018 | 0.72 | 1.62 | 1.24 |
| 2019 | -0.37 | 0.07 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.28 | 0.20 |
