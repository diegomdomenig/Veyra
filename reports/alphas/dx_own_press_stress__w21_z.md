# dx_own_press_stress__w21_z

Holder pressure (parent formula, 21-session, orthogonalised) traded only when the known VIX is above its trailing 252-session median, zero otherwise [w=21, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, best half-life | 1.04 |
| **Sharpe, net of 5 bps/side** | **0.72** |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.58 |
| annual return, net of 5 bps | 1.75% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | 1.39% / 1.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | -0.06 | 0.02 | 0.00 | -0.02 | 0.07 | 0.07 | -0.11 | 0.01 | 0.02 | -0.03 | -0.03 | -0.01 | 0.01 | 0.04 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 1.10 | -1.06% | 2.78% | 22.1% |
| 2 | 0.64 | 1.24 | 1.44% | 1.08% | 8.6% |
| 5 | 0.64 | 1.10 | 1.47% | 0.79% | 6.3% |
| 10 | 0.67 | 1.04 | 1.59% | 0.63% | 5.0% |
| 20 | 0.72 | 1.04 | 1.75% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.61 | 0.53 | 0.39 | 0.35 | 0.26 | 0.36 | 0.21 | 0.37 | 0.37 | 0.24 | 0.13 | 0.05 | 0.10 | 0.07 | 0.11 | 0.03 | -0.10 | -0.02 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.20 | 0.62 | 0.31 |
| 2013 | 1.25 | 0.43 | 0.01 |
| 2014 | 1.36 | 1.58 | 1.19 |
| 2015 | 0.09 | 0.79 | 0.40 |
| 2016 | 1.12 | 1.25 | 1.03 |
| 2017 | 0.79 | 0.23 | -0.03 |
| 2018 | 0.95 | 1.66 | 1.28 |
| 2019 | -0.27 | 1.60 | 1.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.76 | 0.68 |
