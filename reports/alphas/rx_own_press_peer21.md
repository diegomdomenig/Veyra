# rx_own_press_peer21

13F holder-portfolio graph (active filers): propagate the holders' other stocks' 21-session return (peer mean).

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, best half-life | 1.09 |
| **Sharpe, net of 5 bps/side** | **0.62** |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year | 1.02% / 1.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.03 | 0.03 | 0.05 | -0.01 | 0.27 | 0.19 | 0.09 | 0.04 | -0.06 | -0.17 | -0.14 | -0.16 | 0.07 | 0.15 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 1.02 | -1.65% | 3.76% | 29.9% |
| 2 | -0.00 | 0.89 | -0.01% | 1.76% | 14.0% |
| 5 | 0.28 | 0.97 | 0.63% | 1.27% | 10.1% |
| 10 | 0.49 | 1.05 | 1.08% | 1.01% | 8.0% |
| 20 | 0.62 | 1.09 | 1.39% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.29 | 0.25 | 0.23 | 0.20 | 0.18 | 0.13 | 0.22 | 0.23 | 0.23 | 0.25 | 0.27 | 0.33 | 0.35 | 0.33 | 0.28 | 0.23 | 0.26 | 0.22 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 0.60 | 0.01 |
| 2013 | 0.94 | 2.02 | 1.53 |
| 2014 | 0.91 | 1.67 | 1.21 |
| 2015 | 0.28 | 0.76 | 0.33 |
| 2016 | -0.23 | 0.56 | 0.15 |
| 2017 | -0.22 | 1.10 | 0.60 |
| 2018 | 0.90 | 1.77 | 1.32 |
| 2019 | -0.15 | 0.40 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.35 | 0.35 |
