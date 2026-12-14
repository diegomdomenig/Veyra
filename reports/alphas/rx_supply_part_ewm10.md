# rx_supply_part_ewm10

Partners named in filings: EWM (halflife 10) of their industry-relative daily return, only while the name has partners (propagation over 1-3 weeks).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.94% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 36% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.03 | 0.02 | -0.04 | -0.06 | 0.17 | 0.03 | 0.04 | 0.00 | -0.02 | -0.06 | -0.07 | -0.04 | 0.02 | 0.04 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.51 | -3.27% | 4.05% | 32.1% |
| 2 | -0.82 | 0.12 | -1.40% | 1.35% | 10.7% |
| 5 | -0.66 | 0.02 | -1.15% | 0.94% | 7.5% |
| 10 | -0.49 | 0.06 | -0.87% | 0.73% | 5.8% |
| 20 | -0.21 | 0.26 | -0.38% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.14 | 0.15 | 0.14 | 0.08 | 0.09 | 0.13 | 0.12 | 0.08 | 0.03 | 0.10 | 0.09 | 0.10 | 0.12 | 0.19 | 0.19 | 0.15 | 0.16 | 0.20 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | -0.22 | -0.71 |
| 2013 | 0.46 | 0.89 | 0.40 |
| 2014 | 0.24 | -0.21 | -0.72 |
| 2015 | 0.41 | -0.53 | -0.97 |
| 2016 | 0.41 | 0.93 | 0.54 |
| 2017 | 0.13 | -0.56 | -1.14 |
| 2018 | 0.37 | 1.38 | 0.93 |
| 2019 | 0.01 | 0.00 | -0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.40 | 0.07 |
