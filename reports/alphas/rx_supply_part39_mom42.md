# rx_supply_part39_mom42

Partners named in filings over the last 39 months: their 42-session log return -> the name (partner momentum).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 1.00 |
| **Sharpe, net of 5 bps/side** | **0.60** |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 1.21% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | 0.03 | 0.02 | 0.01 | -0.00 | 0.36 | 0.06 | 0.15 | 0.03 | -0.11 | -0.16 | -0.18 | -0.14 | 0.05 | 0.17 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.68 | -1.45% | 2.57% | 20.4% |
| 2 | -0.01 | 0.68 | -0.01% | 0.98% | 7.8% |
| 5 | 0.18 | 0.72 | 0.33% | 0.71% | 5.7% |
| 10 | 0.38 | 0.84 | 0.70% | 0.59% | 4.7% |
| 20 | 0.60 | 1.00 | 1.12% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.23 | 0.22 | 0.19 | 0.20 | 0.21 | 0.23 | 0.23 | 0.25 | 0.23 | 0.27 | 0.26 | 0.24 | 0.25 | 0.22 | 0.23 | 0.21 | 0.19 | 0.20 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 0.95 | 0.52 |
| 2013 | 0.51 | 1.39 | 0.92 |
| 2014 | 0.46 | 0.95 | 0.54 |
| 2015 | 0.34 | 1.68 | 1.33 |
| 2016 | 0.33 | 0.61 | 0.28 |
| 2017 | -0.03 | 0.50 | 0.03 |
| 2018 | 0.35 | 0.98 | 0.60 |
| 2019 | 0.18 | 0.97 | 0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.30 | 0.06 |
