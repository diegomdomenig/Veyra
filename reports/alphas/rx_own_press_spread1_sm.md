# rx_own_press_spread1_sm

13F holder-portfolio graph (active filers): minus own-minus-peer daily return spread, 5-session linear decay.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 3.88 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, best half-life | 1.08 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 19.7% |
| cost-model cost a year | 3.69% |
| long leg / short leg excess return a year | 1.58% / 1.49% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.33 | 0.06 | -0.13 | -0.04 | 0.13 | -0.36 | -0.59 | -0.13 | -0.15 | 0.11 | 0.23 | 0.12 | 0.20 | -0.07 | 0.55 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.60 | 1.05 | -6.37% | 8.69% | 69.0% |
| 2 | -0.79 | 1.19 | -2.00% | 4.75% | 37.7% |
| 5 | -0.11 | 1.25 | -0.29% | 3.34% | 26.5% |
| 10 | 0.12 | 1.08 | 0.34% | 2.49% | 19.7% |
| 20 | 0.05 | 0.71 | 0.17% | 1.84% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.25 | 0.19 | 0.24 | 0.12 | 0.24 | 0.19 | 0.12 | 0.02 | 0.01 | 0.09 | 0.04 | -0.09 | -0.13 | -0.19 | 0.03 | 0.15 | 0.13 | 0.01 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 2.71 | 1.62 |
| 2013 | 0.70 | 1.81 | 0.60 |
| 2014 | 0.88 | -0.41 | -1.28 |
| 2015 | 1.31 | -0.16 | -0.94 |
| 2016 | 0.48 | 2.07 | 1.17 |
| 2017 | 0.78 | 1.62 | 0.42 |
| 2018 | 1.07 | 0.39 | -0.62 |
| 2019 | 0.38 | 1.47 | 0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.63 | 1.21 |
