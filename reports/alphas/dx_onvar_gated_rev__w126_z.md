# dx_onvar_gated_rev__w126_z

Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight variance share over W sessions) [W=126, z].

Family D, catalogue idea K5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 26.6% |
| cost-model cost a year | 6.68% |
| long leg / short leg excess return a year | 0.89% / 0.96% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.32 | 0.06 | -0.14 | -0.08 | 0.13 | -0.45 | -0.51 | -0.17 | -0.12 | 0.14 | 0.28 | 0.13 | 0.25 | -0.11 | 0.56 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.46 | 0.32 | -17.11% | 17.87% | 141.8% |
| 2 | -2.36 | 0.61 | -7.88% | 9.66% | 76.7% |
| 5 | -1.24 | 0.71 | -4.22% | 6.40% | 50.8% |
| 10 | -0.70 | 0.67 | -2.48% | 4.61% | 36.6% |
| 20 | -0.46 | 0.49 | -1.75% | 3.36% | 26.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.07 | 0.03 | 0.15 | -0.09 | 0.04 | 0.17 | 0.13 | 0.05 | 0.00 | 0.05 | 0.09 | 0.10 | 0.06 | -0.20 | -0.01 | 0.10 | 0.21 | -0.17 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.53 | 1.74 | 0.67 |
| 2013 | 0.56 | 1.03 | -0.29 |
| 2014 | 1.02 | -0.96 | -1.80 |
| 2015 | 0.93 | -0.72 | -1.42 |
| 2016 | 0.66 | 2.14 | 1.24 |
| 2017 | 0.59 | 0.39 | -0.69 |
| 2018 | 0.63 | -0.16 | -1.20 |
| 2019 | 0.67 | 1.13 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.74 | 1.04 |
