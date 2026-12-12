# rx_own_press_hiturn_spread21

13F holder-portfolio graph (high-turnover active filers): minus own-minus-peer 21-session return spread.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, best half-life | 1.10 |
| **Sharpe, net of 5 bps/side** | **0.34** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 13.6% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year | 1.42% / 1.41% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.31 | 0.04 | -0.12 | -0.05 | 0.15 | -0.31 | -0.45 | -0.11 | -0.15 | 0.12 | 0.20 | 0.13 | 0.17 | -0.08 | 0.39 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 1.12 | -1.02% | 3.62% | 28.7% |
| 2 | 0.34 | 1.10 | 0.87% | 1.72% | 13.6% |
| 5 | 0.33 | 0.90 | 0.89% | 1.26% | 10.0% |
| 10 | 0.16 | 0.60 | 0.46% | 1.01% | 8.0% |
| 20 | -0.02 | 0.31 | -0.08% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.27 | 0.21 | 0.20 | 0.20 | 0.17 | 0.15 | 0.09 | 0.08 | 0.03 | -0.02 | -0.03 | -0.10 | -0.14 | -0.12 | -0.18 | -0.17 | -0.23 | -0.28 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 2.67 | 1.77 |
| 2013 | 0.53 | 1.45 | 0.51 |
| 2014 | 0.30 | -0.67 | -1.38 |
| 2015 | -0.36 | -0.10 | -0.75 |
| 2016 | 1.35 | 2.44 | 1.74 |
| 2017 | 0.41 | 1.09 | 0.12 |
| 2018 | -0.10 | -0.02 | -0.82 |
| 2019 | 1.15 | 2.27 | 1.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.25 | 0.66 |
