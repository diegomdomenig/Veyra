# clv_5d.vol

Minus the 5-session mean close location in the day's range.

Family G, catalogue idea G15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.90 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 11.3% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year | 0.67% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.19 | -0.00 | -0.12 | -0.01 | 0.14 | -0.58 | -0.29 | -0.23 | -0.13 | 0.18 | 0.24 | 0.18 | 0.23 | -0.10 | 0.50 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.20 | 1.90 | -4.81% | 7.43% | 58.9% |
| 2 | -1.25 | 1.47 | -1.90% | 3.89% | 30.9% |
| 5 | -0.65 | 1.16 | -1.05% | 2.69% | 21.4% |
| 10 | -0.48 | 0.77 | -0.85% | 1.97% | 15.7% |
| 20 | -0.46 | 0.38 | -0.92% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.05 | 0.04 | -0.01 | -0.01 | -0.01 | -0.01 | 0.06 | 0.02 | -0.04 | -0.03 | -0.03 | -0.11 | -0.04 | -0.08 | -0.05 | -0.02 | -0.15 | -0.28 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 2.10 | 1.10 |
| 2013 | 0.62 | 2.23 | 1.08 |
| 2014 | 0.38 | -0.76 | -1.73 |
| 2015 | 0.92 | -0.55 | -1.24 |
| 2016 | 0.22 | 1.18 | 0.33 |
| 2017 | 0.24 | -0.62 | -1.50 |
| 2018 | -0.03 | -1.14 | -1.85 |
| 2019 | 0.53 | 1.46 | 0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.16 | 0.93 |
