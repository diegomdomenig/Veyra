# rx_own_press_xs_spread21

13F holder-portfolio graph (active filers, peers outside own SIC2): minus own-minus-peer 21-session return spread.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, best half-life | 0.88 |
| **Sharpe, net of 5 bps/side** | **0.32** |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 10.0% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year | 1.17% / 1.21% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.30 | 0.03 | -0.13 | -0.05 | 0.15 | -0.40 | -0.35 | -0.13 | -0.16 | 0.14 | 0.22 | 0.15 | 0.17 | -0.09 | 0.38 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 1.08 | -1.10% | 3.64% | 28.9% |
| 2 | 0.31 | 1.07 | 0.81% | 1.73% | 13.7% |
| 5 | 0.32 | 0.88 | 0.87% | 1.27% | 10.0% |
| 10 | 0.16 | 0.60 | 0.47% | 1.01% | 8.0% |
| 20 | -0.01 | 0.31 | -0.04% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.26 | 0.21 | 0.20 | 0.20 | 0.18 | 0.16 | 0.09 | 0.08 | 0.04 | -0.01 | -0.02 | -0.09 | -0.15 | -0.13 | -0.18 | -0.17 | -0.22 | -0.27 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 2.55 | 1.92 |
| 2013 | 0.54 | 1.11 | 0.41 |
| 2014 | 0.31 | -0.95 | -1.47 |
| 2015 | -0.38 | -0.53 | -1.01 |
| 2016 | 1.38 | 2.19 | 1.67 |
| 2017 | 0.45 | 0.92 | 0.23 |
| 2018 | -0.10 | -0.01 | -0.59 |
| 2019 | 1.16 | 2.06 | 1.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.28 | 0.65 |
