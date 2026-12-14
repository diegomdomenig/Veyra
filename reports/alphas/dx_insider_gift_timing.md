# dx_insider_gift_timing

Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the holding) filed in the last h sessions [h=60, rank].

Family D, catalogue idea IN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.64% / -1.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.10 | 0.02 | -0.04 | -0.13 | -0.34 | 0.01 | -0.22 | -0.01 | 0.18 | 0.15 | 0.15 | 0.20 | -0.13 | 0.18 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.24 | -1.41% | 0.73% | 5.8% |
| 2 | -0.72 | -0.29 | -1.31% | 0.53% | 4.2% |
| 5 | -0.70 | -0.30 | -1.25% | 0.46% | 3.7% |
| 10 | -0.69 | -0.32 | -1.23% | 0.41% | 3.3% |
| 20 | -0.70 | -0.35 | -1.20% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.50 | 0.52 | 0.51 | 0.51 | 0.49 | 0.49 | 0.51 | 0.52 | 0.52 | 0.54 | 0.56 | 0.59 | 0.61 | 0.62 | 0.62 | 0.63 | 0.65 | 0.62 | 0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | -0.82 | -1.22 |
| 2013 | 0.80 | 0.85 | 0.48 |
| 2014 | 0.50 | -0.98 | -1.42 |
| 2015 | 1.21 | -0.78 | -1.22 |
| 2016 | 0.15 | 1.59 | 1.23 |
| 2017 | -0.00 | -2.69 | -3.11 |
| 2018 | 0.47 | 0.13 | -0.19 |
| 2019 | 0.56 | -0.58 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.59 | 0.25 |
