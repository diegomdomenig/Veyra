# dx_own_press_stress

Holder pressure (parent formula, 21-session, orthogonalised) traded only when the known VIX is above its trailing 252-session median, zero otherwise [w=21, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0065 / 3.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.16 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, best half-life | 1.23 |
| **Sharpe, net of 5 bps/side** | **0.76** |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.50% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year | 1.48% / 0.98% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.00 | -0.00 | 0.01 | -0.01 | 0.05 | 0.08 | -0.08 | -0.01 | 0.02 | -0.04 | -0.07 | -0.05 | 0.06 | 0.04 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 1.24 | -1.12% | 2.75% | 21.8% |
| 2 | -0.14 | 0.31 | -0.65% | 1.77% | 14.1% |
| 5 | -0.14 | 0.36 | -0.40% | 1.18% | 9.4% |
| 10 | 0.24 | 0.76 | 0.54% | 0.89% | 7.1% |
| 20 | 0.76 | 1.23 | 1.50% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.61 | 0.55 | 0.40 | 0.38 | 0.34 | 0.44 | 0.27 | 0.41 | 0.41 | 0.31 | 0.24 | 0.13 | 0.16 | 0.18 | 0.19 | 0.12 | -0.07 | -0.07 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.94 | 0.44 | 0.04 |
| 2013 | 1.11 | 1.59 | 0.99 |
| 2014 | 1.22 | 1.75 | 1.16 |
| 2015 | 0.03 | 0.50 | -0.05 |
| 2016 | 1.21 | 1.61 | 1.25 |
| 2017 | 0.93 | 1.62 | 1.14 |
| 2018 | 1.07 | 1.56 | 1.06 |
| 2019 | -0.24 | 0.87 | 0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.74 | 0.65 |
