# dx_guide_own_drift__h10_z

Own guidance news: Jev guidance-category articles scored by the mean of direction (P(up) - P(down)) and centred surprise, from the known session, linear decay over h sessions [h=10, z].

Family D, catalogue idea NW9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0147 / 4.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year | 0.68% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.03 | 0.18 | -0.01 | 0.01 | 0.03 | 0.49 | -0.04 | 0.20 | 0.03 | -0.18 | -0.12 | -0.19 | -0.10 | 0.13 | 0.29 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.62 | -2.70% | 4.16% | 33.0% |
| 2 | -0.87 | 0.43 | -2.00% | 2.73% | 21.6% |
| 5 | -0.74 | 0.32 | -1.48% | 1.88% | 14.9% |
| 10 | -0.56 | 0.27 | -1.02% | 1.28% | 10.2% |
| 20 | -0.33 | 0.29 | -0.59% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.08 | 0.18 | 0.26 | 0.10 | 0.04 | 0.03 | 0.06 | 0.04 | 0.16 | 0.07 | 0.08 | 0.09 | -0.04 | -0.17 | -0.16 | -0.07 | 0.01 | 0.05 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.66 | 0.10 | -0.65 |
| 2013 | 0.06 | -0.90 | -1.71 |
| 2014 | 0.14 | -0.49 | -1.15 |
| 2015 | 1.03 | 2.12 | 1.54 |
| 2016 | -0.05 | -0.75 | -1.27 |
| 2017 | -0.22 | 2.09 | 1.39 |
| 2018 | 0.57 | 0.44 | -0.17 |
| 2019 | -0.99 | -0.18 | -0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.06 | -0.02 |
