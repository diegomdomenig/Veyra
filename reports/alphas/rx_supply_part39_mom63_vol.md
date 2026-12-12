# rx_supply_part39_mom63_vol

Partners named in filings over the last 39 months: their 63-session log return -> the name, volatility-scaled positions.

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.97 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, best half-life | 1.00 |
| **Sharpe, net of 5 bps/side** | **0.53** |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 1.12% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.04 | 0.01 | 0.02 | 0.01 | 0.37 | 0.05 | 0.19 | 0.03 | -0.11 | -0.16 | -0.20 | -0.14 | 0.04 | 0.18 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.71 | -1.25% | 2.11% | 16.8% |
| 2 | 0.07 | 0.83 | 0.10% | 0.82% | 6.5% |
| 5 | 0.29 | 0.90 | 0.42% | 0.61% | 4.9% |
| 10 | 0.44 | 0.97 | 0.65% | 0.52% | 4.1% |
| 20 | 0.53 | 1.00 | 0.80% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.29 | 0.27 | 0.29 | 0.28 | 0.31 | 0.32 | 0.30 | 0.28 | 0.29 | 0.31 | 0.32 | 0.30 | 0.27 | 0.28 | 0.29 | 0.26 | 0.26 | 0.26 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 1.31 | 0.78 |
| 2013 | 0.43 | 1.09 | 0.53 |
| 2014 | 0.46 | 0.05 | -0.42 |
| 2015 | 0.57 | 1.68 | 1.30 |
| 2016 | 0.27 | 0.81 | 0.36 |
| 2017 | 0.15 | -0.02 | -0.60 |
| 2018 | 0.31 | 0.98 | 0.57 |
| 2019 | 0.28 | 1.88 | 1.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.31 | 0.15 |
