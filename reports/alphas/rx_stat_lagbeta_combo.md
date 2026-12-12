# rx_stat_lagbeta_combo

Equal-weight rank blend of the three lag-beta catch-up signals (market, SIC2 industry and correlation-peer basket) (propagate).

Family B, catalogue idea B2,B15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.01 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | -0.37 |
| **Sharpe, net of 5 bps/side** | **-2.30** |
| Sharpe, net, traded one session later | -2.59 |
| Sharpe, net of the cost model ($100M) | -3.52 |
| annual return, net of 5 bps | -4.08% |
| daily turnover | 25.2% |
| cost-model cost a year | 5.39% |
| long leg / short leg excess return a year | -0.15% / -0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.03 | 0.01 | 0.04 | -0.01 | 0.02 | 0.06 | -0.09 | -0.00 | 0.02 | -0.05 | 0.07 | -0.03 | -0.00 | 0.02 | -2.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.51 | 0.99 | -14.08% | 15.40% | 122.2% |
| 2 | -5.90 | 0.55 | -9.79% | 10.44% | 82.9% |
| 5 | -4.10 | 0.20 | -6.82% | 6.90% | 54.8% |
| 10 | -2.94 | -0.03 | -5.05% | 4.75% | 37.7% |
| 20 | -2.30 | -0.37 | -4.08% | 3.17% | 25.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.08 | -0.05 | -0.05 | -0.02 | -0.23 | -0.01 | 0.16 | -0.02 | -0.14 | -0.09 | 0.11 | -0.08 | 0.00 | -0.20 | 0.03 | -0.05 | -0.03 | -0.17 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | -0.89 | -3.36 |
| 2013 | 0.38 | 2.13 | 0.46 |
| 2014 | 0.38 | -0.66 | -2.85 |
| 2015 | 0.62 | 0.27 | -2.18 |
| 2016 | 0.22 | -0.89 | -2.55 |
| 2017 | 0.35 | 0.09 | -1.69 |
| 2018 | 0.77 | -1.68 | -3.24 |
| 2019 | 0.17 | -1.13 | -3.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.32 | 0.32 |
