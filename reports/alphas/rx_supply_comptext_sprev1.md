# rx_supply_comptext_sprev1

Competitors named in the same filing sentences (by-product of the supply-chain text scan): minus today's own-minus-competitors log return spread (1-day reversion).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0121 |
| IC information ratio, annualised | 3.70 |
| IC t-stat (Newey-West, 10 lags) | 8.27 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.18 |
| Sharpe, gross, best half-life | 1.05 |
| **Sharpe, net of 5 bps/side** | **-0.71** |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 26.6% |
| cost-model cost a year | 5.48% |
| long leg / short leg excess return a year | 1.81% / 0.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 63% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.21 | 0.02 | -0.10 | -0.02 | 0.13 | -0.39 | -0.41 | -0.13 | -0.15 | 0.12 | 0.16 | 0.11 | 0.18 | -0.06 | 0.37 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.09 | 2.18 | -13.08% | 16.85% | 133.7% |
| 2 | -2.82 | 2.20 | -5.22% | 9.05% | 71.8% |
| 5 | -1.52 | 1.93 | -2.85% | 6.24% | 49.5% |
| 10 | -0.93 | 1.58 | -1.79% | 4.57% | 36.3% |
| 20 | -0.71 | 1.05 | -1.45% | 3.35% | 26.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.21 | 0.17 | 0.01 | 0.10 | -0.05 | -0.10 | 0.00 | 0.10 | 0.17 | 0.12 | 0.01 | 0.11 | 0.07 | -0.10 | -0.17 | -0.01 | 0.01 | 0.22 | -0.03 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.92 | 2.16 | 0.41 |
| 2013 | 1.69 | 1.42 | -0.79 |
| 2014 | 1.71 | 1.84 | -0.09 |
| 2015 | 1.66 | -0.55 | -2.11 |
| 2016 | 0.99 | 2.26 | 0.47 |
| 2017 | 0.99 | 0.96 | -0.89 |
| 2018 | 0.79 | -0.13 | -1.69 |
| 2019 | 0.90 | 0.70 | -0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.92 | 1.33 | 1.31 |
