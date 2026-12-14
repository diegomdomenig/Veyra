# dx_macro_shock_diffusion__w3_z

Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, credit, dollar and gold ETF returns x the factor's 3-session return, z-scored and averaged [w=3, z].

Family D, catalogue idea R1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.92** |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -2.94% |
| daily turnover | 19.7% |
| cost-model cost a year | 4.62% |
| long leg / short leg excess return a year | -0.49% / 0.27% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | 0.00 | -0.00 | 0.08 | 0.02 | 0.15 | 0.18 | 0.14 | -0.03 | -0.05 | -0.19 | -0.14 | -0.17 | 0.10 | 0.12 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.20 | 0.25 | -9.99% | 10.52% | 83.5% |
| 2 | -2.25 | -0.12 | -6.98% | 6.34% | 50.3% |
| 5 | -1.43 | 0.10 | -4.46% | 4.50% | 35.7% |
| 10 | -1.10 | 0.02 | -3.50% | 3.32% | 26.4% |
| 20 | -0.92 | -0.06 | -2.94% | 2.48% | 19.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.07 | -0.29 | -0.10 | -0.25 | -0.06 | -0.20 | -0.03 | -0.09 | 0.02 | -0.00 | 0.01 | 0.03 | -0.00 | 0.01 | -0.03 | -0.12 | -0.18 | -0.31 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | -0.40 | -1.58 |
| 2013 | 0.16 | -0.03 | -1.38 |
| 2014 | 0.02 | 0.82 | -0.03 |
| 2015 | -0.17 | 0.67 | 0.23 |
| 2016 | -0.24 | -0.35 | -1.00 |
| 2017 | 0.06 | -0.27 | -1.28 |
| 2018 | 0.02 | -0.05 | -1.24 |
| 2019 | 0.36 | -1.36 | -2.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.03 | -0.07 |
