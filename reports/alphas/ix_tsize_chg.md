# ix_tsize_chg

Minus log of the 5-session over the previous 63-session mean trade size (tick data).

Family J, catalogue idea G11,J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 8.4% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year | 0.33% / 0.08% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | -0.02 | 0.11 | -0.03 | 0.07 | 0.03 | 0.59 | 0.06 | 0.23 | -0.22 | -0.23 | -0.23 | -0.23 | -0.21 | 0.14 | 0.46 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.61 | -0.13 | -4.94% | 4.52% | 35.8% |
| 2 | -1.91 | 0.05 | -2.78% | 2.60% | 20.6% |
| 5 | -1.15 | 0.14 | -1.82% | 1.80% | 14.3% |
| 10 | -0.72 | 0.21 | -1.23% | 1.35% | 10.7% |
| 20 | -0.43 | 0.24 | -0.83% | 1.05% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.33 | 0.31 | 0.29 | 0.30 | 0.24 | 0.24 | 0.19 | 0.19 | 0.21 | 0.21 | 0.20 | 0.20 | 0.21 | 0.19 | 0.19 | 0.20 | 0.18 | 0.13 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | -0.18 | -0.99 |
| 2013 | -0.25 | 0.47 | -0.38 |
| 2014 | 0.30 | 0.57 | -0.06 |
| 2015 | 0.55 | 0.52 | -0.02 |
| 2016 | 0.68 | -0.90 | -1.55 |
| 2017 | 0.74 | 1.06 | 0.38 |
| 2018 | 0.13 | 0.44 | -0.21 |
| 2019 | -0.49 | -0.08 | -0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.26 |
