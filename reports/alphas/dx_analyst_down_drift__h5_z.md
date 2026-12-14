# dx_analyst_down_drift__h5_z

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=5, z].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.70** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year | -0.37% / 0.26% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.08 | 0.16 | -0.07 | 0.07 | -0.00 | 0.39 | -0.08 | 0.27 | -0.17 | -0.18 | -0.17 | -0.17 | -0.13 | 0.14 | 0.27 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.87 | -3.19% | 5.74% | 45.6% |
| 2 | -0.84 | 0.59 | -2.13% | 3.39% | 26.9% |
| 5 | -0.70 | 0.40 | -1.47% | 2.07% | 16.4% |
| 10 | -0.70 | 0.14 | -1.31% | 1.34% | 10.6% |
| 20 | -0.70 | -0.06 | -1.22% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.17 | -0.37 | -0.34 | -0.30 | -0.21 | -0.13 | -0.07 | -0.14 | -0.21 | -0.25 | -0.38 | -0.52 | -0.27 | -0.13 | -0.06 | -0.05 | -0.00 | -0.12 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.65 | 0.47 | -0.23 |
| 2013 | 0.44 | 1.15 | 0.41 |
| 2014 | -0.24 | 0.61 | -0.03 |
| 2015 | -0.86 | 0.70 | 0.15 |
| 2016 | -0.94 | -1.33 | -1.87 |
| 2017 | 0.20 | 0.28 | -0.42 |
| 2018 | -0.70 | -1.75 | -2.41 |
| 2019 | 0.10 | -0.30 | -0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.45 | -0.31 |
