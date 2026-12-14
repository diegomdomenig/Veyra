# dx_own_press_stress__w42_z

Holder pressure (parent formula, 42-session, orthogonalised) traded only when the known VIX is above its trailing 252-session median, zero otherwise [w=42, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, best half-life | 1.09 |
| **Sharpe, net of 5 bps/side** | **0.62** |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year | 1.19% / 1.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.06 | 0.04 | 0.01 | -0.06 | 0.01 | 0.12 | -0.06 | -0.01 | 0.05 | -0.02 | -0.01 | -0.02 | 0.02 | 0.04 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 1.17 | -0.57% | 2.42% | 19.2% |
| 2 | 0.62 | 1.09 | 1.42% | 0.83% | 6.6% |
| 5 | 0.48 | 0.86 | 1.11% | 0.62% | 4.9% |
| 10 | 0.45 | 0.79 | 1.03% | 0.51% | 4.0% |
| 20 | 0.45 | 0.75 | 0.99% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.58 | 0.43 | 0.26 | 0.30 | 0.23 | 0.24 | 0.11 | 0.16 | 0.17 | 0.04 | -0.01 | 0.03 | -0.13 | -0.12 | -0.07 | -0.26 | -0.37 | -0.20 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.68 | 0.80 | 0.39 |
| 2013 | 0.14 | 0.91 | 0.32 |
| 2014 | 1.05 | 1.14 | 0.54 |
| 2015 | 0.33 | 0.83 | 0.32 |
| 2016 | 1.52 | 2.37 | 2.00 |
| 2017 | 1.00 | 1.07 | 0.66 |
| 2018 | 0.74 | 0.93 | 0.33 |
| 2019 | 0.16 | 0.54 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.83 | 0.46 |
