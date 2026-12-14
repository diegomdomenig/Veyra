# dx_guide_own_drift__h10_z

Own guidance news: Jev guidance-category articles scored by the mean of direction (P(up) - P(down)) and centred surprise, from the known session, linear decay over h sessions [h=10, z].

Family D, catalogue idea NW9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year | 0.63% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | 0.18 | -0.01 | 0.01 | 0.04 | 0.48 | -0.04 | 0.20 | 0.03 | -0.17 | -0.12 | -0.18 | -0.09 | 0.13 | 0.28 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.72 | -2.58% | 4.17% | 33.1% |
| 2 | -0.84 | 0.49 | -1.86% | 2.70% | 21.4% |
| 5 | -0.78 | 0.33 | -1.50% | 1.88% | 14.9% |
| 10 | -0.62 | 0.25 | -1.10% | 1.29% | 10.2% |
| 20 | -0.39 | 0.25 | -0.67% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.10 | 0.17 | 0.24 | 0.12 | 0.11 | 0.10 | 0.09 | 0.04 | 0.13 | 0.09 | 0.15 | 0.13 | 0.02 | -0.05 | -0.02 | -0.00 | 0.04 | 0.06 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | 0.23 | -0.50 |
| 2013 | 0.00 | -0.84 | -1.67 |
| 2014 | -0.00 | -0.61 | -1.31 |
| 2015 | 0.95 | 1.91 | 1.31 |
| 2016 | -0.30 | -0.61 | -1.16 |
| 2017 | -0.23 | 2.06 | 1.32 |
| 2018 | 0.34 | 0.40 | -0.25 |
| 2019 | -0.45 | -0.36 | -0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.04 | -0.03 |
