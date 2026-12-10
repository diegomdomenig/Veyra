# rev_volume_5d.plain

Industry-relative 5-session reversal, stronger on high abnormal volume.

Family A, catalogue idea G8; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.06** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 18.1% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year | 1.63% / 1.12% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.43 | 0.18 | -0.11 | -0.01 | -0.30 | -0.52 | -0.13 | -0.13 | 0.10 | 0.44 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 0.65 | -5.23% | 6.95% | 55.1% |
| 2 | -0.60 | 0.80 | -1.88% | 4.13% | 32.8% |
| 5 | -0.12 | 0.87 | -0.40% | 3.01% | 23.9% |
| 10 | 0.06 | 0.77 | 0.21% | 2.28% | 18.1% |
| 20 | 0.05 | 0.54 | 0.20% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.25 | 0.23 | 0.26 | 0.26 | 0.21 | 0.18 | 0.23 | 0.20 | 0.21 | 0.19 | 0.01 | -0.02 | -0.11 | -0.15 | 0.01 | 0.20 | 0.11 | -0.03 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.93 | 1.07 |
| 2013 | 1.06 | 2.17 | 1.05 |
| 2014 | 0.85 | -0.18 | -0.80 |
| 2015 | 0.48 | -0.36 | -0.91 |
| 2016 | 0.17 | 0.99 | 0.40 |
| 2017 | 1.02 | 1.22 | 0.23 |
| 2018 | 0.85 | 0.39 | -0.32 |
| 2019 | 0.06 | 1.28 | 0.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.46 | 0.97 |
