# dx_onvar_gated_rev__w252_z

Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight variance share over W sessions) [W=252, z].

Family D, catalogue idea K5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 4.10 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 26.8% |
| cost-model cost a year | 6.78% |
| long leg / short leg excess return a year | 1.01% / 1.13% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.33 | 0.06 | -0.14 | -0.08 | 0.13 | -0.46 | -0.52 | -0.17 | -0.12 | 0.15 | 0.29 | 0.13 | 0.24 | -0.10 | 0.57 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.36 | 0.47 | -16.65% | 17.86% | 141.8% |
| 2 | -2.26 | 0.74 | -7.47% | 9.67% | 76.7% |
| 5 | -1.13 | 0.84 | -3.82% | 6.41% | 50.9% |
| 10 | -0.61 | 0.78 | -2.14% | 4.63% | 36.8% |
| 20 | -0.39 | 0.56 | -1.49% | 3.38% | 26.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.06 | 0.07 | 0.17 | -0.10 | 0.03 | 0.17 | 0.13 | 0.05 | -0.01 | 0.01 | 0.10 | 0.10 | 0.07 | -0.20 | -0.05 | 0.09 | 0.18 | -0.17 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 1.94 | 0.89 |
| 2013 | 0.48 | 0.88 | -0.44 |
| 2014 | 1.08 | -1.13 | -1.96 |
| 2015 | 0.97 | -0.46 | -1.17 |
| 2016 | 0.63 | 2.05 | 1.16 |
| 2017 | 0.61 | 0.62 | -0.49 |
| 2018 | 0.68 | -0.18 | -1.23 |
| 2019 | 0.65 | 1.33 | 0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.82 | 1.00 |
