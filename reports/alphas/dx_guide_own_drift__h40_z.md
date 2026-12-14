# dx_guide_own_drift__h40_z

Own guidance news: Jev guidance-category articles scored by the mean of direction (P(up) - P(down)) and centred surprise, from the known session, linear decay over h sessions [h=40, z].

Family D, catalogue idea NW9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | 0.0095 / 4.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year | 0.75% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | 0.18 | -0.03 | 0.01 | 0.01 | 0.54 | -0.05 | 0.23 | 0.04 | -0.17 | -0.13 | -0.18 | -0.10 | 0.14 | 0.34 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.55 | -0.66% | 1.46% | 11.6% |
| 2 | -0.37 | 0.33 | -0.69% | 1.06% | 8.4% |
| 5 | -0.33 | 0.28 | -0.60% | 0.87% | 6.9% |
| 10 | -0.23 | 0.30 | -0.41% | 0.70% | 5.6% |
| 20 | -0.12 | 0.31 | -0.22% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.23 | 0.24 | 0.19 | 0.13 | 0.13 | 0.14 | 0.16 | 0.17 | 0.19 | 0.18 | 0.18 | 0.15 | 0.14 | 0.14 | 0.16 | 0.20 | 0.21 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.62 | 0.62 | 0.11 |
| 2013 | 0.00 | -1.47 | -2.02 |
| 2014 | 0.75 | -0.04 | -0.51 |
| 2015 | 0.80 | 2.45 | 2.04 |
| 2016 | -0.11 | -1.06 | -1.44 |
| 2017 | 0.49 | 1.88 | 1.41 |
| 2018 | 0.14 | 0.43 | -0.01 |
| 2019 | 0.04 | -0.30 | -0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.24 | 0.31 |
