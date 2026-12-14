# dx_own_press_stress__w10_z

Holder pressure (parent formula, 10-session, orthogonalised) traded only when the known VIX is above its trailing 252-session median, zero otherwise [w=10, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 2.46 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, best half-life | 1.00 |
| **Sharpe, net of 5 bps/side** | **0.63** |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year | 1.44% / 1.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.05 | 0.04 | 0.00 | -0.03 | 0.06 | 0.07 | -0.10 | 0.00 | 0.02 | -0.01 | -0.04 | 0.01 | 0.01 | 0.04 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 1.23 | -1.38% | 3.41% | 27.0% |
| 2 | 0.59 | 1.34 | 1.36% | 1.49% | 11.8% |
| 5 | 0.52 | 1.09 | 1.20% | 1.07% | 8.5% |
| 10 | 0.54 | 1.00 | 1.29% | 0.83% | 6.6% |
| 20 | 0.63 | 1.00 | 1.55% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.77 | 0.48 | 0.36 | 0.57 | 0.36 | 0.29 | 0.08 | 0.31 | 0.48 | 0.26 | 0.19 | 0.20 | 0.45 | 0.34 | 0.22 | 0.06 | 0.04 | 0.02 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.80 | 1.49 | 1.16 |
| 2013 | 0.81 | 0.25 | -0.22 |
| 2014 | 1.87 | 1.87 | 1.43 |
| 2015 | 1.01 | 0.53 | 0.00 |
| 2016 | 0.65 | 1.05 | 0.82 |
| 2017 | -0.02 | -0.22 | -0.53 |
| 2018 | 0.87 | 1.86 | 1.38 |
| 2019 | 0.73 | 1.13 | 0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 1.11 | 0.96 |
