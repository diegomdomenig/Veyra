# dx_macro_shock_diffusion

Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, credit, dollar and gold ETF returns x the factor's 3-session return, z-scored and averaged [w=3, rank].

Family D, catalogue idea R1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.00 |
| **Sharpe, net of 5 bps/side** | **-1.07** |
| Sharpe, net, traded one session later | -1.16 |
| Sharpe, net of the cost model ($100M) | -1.68 |
| annual return, net of 5 bps | -2.76% |
| daily turnover | 20.0% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year | -0.27% / 0.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | 0.02 | -0.01 | 0.06 | 0.02 | 0.16 | 0.18 | 0.14 | -0.04 | -0.05 | -0.18 | -0.13 | -0.16 | 0.10 | 0.12 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.03 | 0.21 | -10.04% | 10.31% | 81.8% |
| 2 | -2.73 | -0.08 | -6.88% | 6.44% | 51.1% |
| 5 | -1.78 | 0.14 | -4.49% | 4.59% | 36.4% |
| 10 | -1.34 | 0.08 | -3.44% | 3.40% | 27.0% |
| 20 | -1.07 | 0.00 | -2.76% | 2.52% | 20.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | -0.27 | -0.09 | -0.22 | -0.04 | -0.19 | 0.01 | -0.10 | 0.03 | 0.01 | 0.10 | 0.09 | 0.05 | 0.03 | -0.02 | -0.11 | -0.16 | -0.25 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | -0.47 | -1.98 |
| 2013 | 0.13 | -0.15 | -1.77 |
| 2014 | 0.03 | 1.02 | -0.04 |
| 2015 | 0.11 | 0.83 | 0.26 |
| 2016 | -0.42 | -0.66 | -1.49 |
| 2017 | -0.07 | 0.20 | -1.07 |
| 2018 | -0.10 | -0.23 | -1.66 |
| 2019 | 0.40 | -0.86 | -2.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.06 | -0.06 |
