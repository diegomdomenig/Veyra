# dx_macro_shock_diffusion__w6_z

Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, credit, dollar and gold ETF returns x the factor's 6-session return, z-scored and averaged [w=6, z].

Family D, catalogue idea R1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 14.5% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year | -0.01% / 0.95% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.17 | 0.01 | 0.01 | 0.06 | -0.00 | 0.12 | 0.18 | 0.08 | -0.03 | -0.04 | -0.14 | -0.13 | -0.14 | 0.09 | 0.09 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.26 | 0.36 | -7.13% | 8.00% | 63.5% |
| 2 | -1.20 | 0.26 | -3.83% | 4.41% | 35.0% |
| 5 | -0.77 | 0.30 | -2.48% | 3.19% | 25.3% |
| 10 | -0.47 | 0.36 | -1.54% | 2.45% | 19.4% |
| 20 | -0.34 | 0.30 | -1.11% | 1.82% | 14.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | -0.19 | -0.07 | -0.16 | -0.08 | -0.21 | 0.04 | -0.18 | 0.05 | 0.02 | -0.10 | -0.00 | -0.01 | -0.07 | -0.21 | -0.41 | -0.46 | -0.34 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | 0.21 | -0.72 |
| 2013 | 0.17 | 0.12 | -0.87 |
| 2014 | -0.37 | 1.75 | 1.16 |
| 2015 | 0.43 | 1.34 | 0.99 |
| 2016 | 0.41 | 0.45 | -0.07 |
| 2017 | -0.00 | -2.13 | -2.95 |
| 2018 | 0.23 | 0.28 | -0.63 |
| 2019 | -0.42 | -0.48 | -1.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.06 | -0.11 |
