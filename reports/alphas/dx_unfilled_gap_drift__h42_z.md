# dx_unfilled_gap_drift__h42_z

Linearly decayed H-session mean of z(overnight gap) x unfilled share x abnormal dollar volume [H=42, z].

Family D, catalogue idea P5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.28 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.11% / -0.57% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.19 | 0.13 | 0.02 | 0.04 | -0.01 | 0.66 | 0.10 | 0.18 | 0.14 | -0.21 | -0.21 | -0.23 | -0.18 | 0.13 | 0.53 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.13 | -2.24% | 1.70% | 13.5% |
| 2 | -0.89 | -0.29 | -1.99% | 1.10% | 8.7% |
| 5 | -0.87 | -0.37 | -1.95% | 0.88% | 7.0% |
| 10 | -0.76 | -0.34 | -1.76% | 0.71% | 5.7% |
| 20 | -0.61 | -0.28 | -1.52% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.12 | 0.12 | 0.09 | 0.09 | 0.09 | 0.15 | 0.12 | 0.14 | 0.15 | 0.20 | 0.20 | 0.22 | 0.20 | 0.18 | 0.13 | 0.13 | 0.15 | 0.15 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.47 | -1.39 | -1.72 |
| 2013 | 0.27 | 0.23 | -0.11 |
| 2014 | 0.30 | 0.46 | 0.09 |
| 2015 | 0.86 | 0.87 | 0.55 |
| 2016 | -0.15 | -2.93 | -3.26 |
| 2017 | 0.09 | 1.44 | 1.11 |
| 2018 | 0.07 | 0.25 | -0.08 |
| 2019 | -0.55 | -0.95 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.08 | -0.01 |
