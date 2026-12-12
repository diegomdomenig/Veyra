# rx_supply_part_mom42

Partners named in filings: their 42-session log return -> the name (partner momentum).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **0.22** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.73% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 36% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | 0.02 | 0.02 | -0.05 | -0.05 | 0.25 | 0.04 | 0.07 | 0.03 | -0.03 | -0.09 | -0.12 | -0.05 | 0.03 | 0.09 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.81 | -1.11% | 2.62% | 20.8% |
| 2 | -0.24 | 0.42 | -0.41% | 0.89% | 7.1% |
| 5 | -0.12 | 0.39 | -0.21% | 0.66% | 5.2% |
| 10 | 0.02 | 0.46 | 0.03% | 0.55% | 4.3% |
| 20 | 0.22 | 0.62 | 0.40% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.28 | 0.28 | 0.26 | 0.27 | 0.29 | 0.27 | 0.29 | 0.29 | 0.28 | 0.35 | 0.31 | 0.26 | 0.27 | 0.25 | 0.24 | 0.19 | 0.18 | 0.18 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | -0.03 | -0.46 |
| 2013 | 0.75 | 0.88 | 0.48 |
| 2014 | 0.42 | 0.23 | -0.18 |
| 2015 | 0.42 | 0.63 | 0.28 |
| 2016 | 0.52 | 0.75 | 0.42 |
| 2017 | -0.08 | 0.01 | -0.46 |
| 2018 | 0.31 | 1.42 | 1.02 |
| 2019 | 0.29 | 0.99 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.22 | 0.19 |
