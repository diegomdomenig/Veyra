# dx_gm_surprise__h80_z

Gross-margin surprise: seasonal difference of quarterly gross margin over the std of the previous 8 such differences, from availability, held h sessions [h=80, z].

Family D, catalogue idea EA17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0058 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.89% / -1.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.05 | 0.07 | -0.00 | -0.04 | 0.44 | -0.03 | 0.16 | 0.14 | -0.16 | -0.11 | -0.06 | -0.05 | 0.13 | 0.26 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.03 | -0.84% | 0.55% | 4.3% |
| 2 | -0.45 | -0.07 | -0.80% | 0.43% | 3.4% |
| 5 | -0.49 | -0.13 | -0.87% | 0.39% | 3.1% |
| 10 | -0.54 | -0.20 | -0.97% | 0.36% | 2.8% |
| 20 | -0.58 | -0.26 | -1.03% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.20 | 0.19 | 0.18 | 0.20 | 0.20 | 0.18 | 0.17 | 0.16 | 0.16 | 0.13 | 0.14 | 0.15 | 0.13 | 0.12 | 0.11 | 0.11 | 0.12 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.66 | 0.30 |
| 2013 | -0.15 | -0.70 | -1.17 |
| 2014 | 0.04 | -1.11 | -1.54 |
| 2015 | 0.64 | 0.77 | 0.35 |
| 2016 | 0.03 | -1.12 | -1.46 |
| 2017 | 0.83 | 2.11 | 1.74 |
| 2018 | 0.50 | 0.51 | 0.16 |
| 2019 | -0.38 | -1.85 | -2.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.25 | 0.26 |
