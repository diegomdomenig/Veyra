# dx_analyst_down_drift__h10_z

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=10, z].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 17.7% |
| cost-model cost a year | 3.55% |
| long leg / short leg excess return a year | -0.14% / 1.23% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.07 | 0.07 | -0.03 | 0.07 | 0.01 | 0.23 | -0.00 | 0.15 | -0.15 | -0.09 | -0.11 | -0.09 | -0.10 | 0.09 | 0.11 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.81 | -1.52% | 3.25% | 25.8% |
| 2 | -0.62 | 0.50 | -1.37% | 2.23% | 17.7% |
| 5 | -0.65 | 0.25 | -1.30% | 1.55% | 12.3% |
| 10 | -0.72 | 0.02 | -1.30% | 1.09% | 8.6% |
| 20 | -0.72 | -0.13 | -1.23% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.25 | -0.35 | -0.31 | -0.28 | -0.25 | -0.18 | -0.18 | -0.28 | -0.29 | -0.28 | -0.29 | -0.35 | -0.17 | -0.15 | -0.22 | -0.28 | -0.28 | -0.40 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | 0.59 | -0.56 |
| 2013 | 0.48 | 1.99 | 0.73 |
| 2014 | -0.44 | 0.83 | -0.34 |
| 2015 | -1.07 | 0.86 | -0.07 |
| 2016 | -0.94 | -0.90 | -2.03 |
| 2017 | 0.28 | 0.36 | -0.78 |
| 2018 | -0.32 | -0.35 | -1.53 |
| 2019 | 0.07 | 0.66 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.42 | -0.36 |
