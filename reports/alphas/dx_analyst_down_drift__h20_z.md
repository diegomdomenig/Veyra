# dx_analyst_down_drift__h20_z

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=20, z].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | 0.61 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 15.4% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year | -0.22% / 1.45% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.08 | 0.11 | -0.03 | 0.06 | 0.01 | 0.23 | -0.01 | 0.16 | -0.18 | -0.09 | -0.11 | -0.11 | -0.10 | 0.10 | 0.13 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.61 | -0.96% | 1.94% | 15.4% |
| 2 | -0.57 | 0.27 | -1.11% | 1.39% | 11.1% |
| 5 | -0.69 | 0.03 | -1.28% | 1.08% | 8.6% |
| 10 | -0.77 | -0.15 | -1.34% | 0.83% | 6.6% |
| 20 | -0.74 | -0.21 | -1.23% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.30 | -0.29 | -0.25 | -0.21 | -0.16 | -0.19 | -0.27 | -0.31 | -0.34 | -0.37 | -0.40 | -0.28 | -0.25 | -0.24 | -0.21 | -0.22 | -0.25 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | 1.19 | 0.07 |
| 2013 | 0.22 | 1.93 | 0.65 |
| 2014 | -0.43 | 1.11 | -0.01 |
| 2015 | -0.80 | 1.09 | 0.25 |
| 2016 | -0.21 | -0.80 | -1.93 |
| 2017 | -0.28 | 0.40 | -0.76 |
| 2018 | -0.08 | -0.15 | -1.24 |
| 2019 | -0.14 | 0.20 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.35 | -0.26 |
