# dx_macro_shock_diffusion__w1_rank

Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, credit, dollar and gold ETF returns x the factor's 1-session return, z-scored and averaged [w=1, rank].

Family D, catalogue idea R1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-1.83** |
| Sharpe, net, traded one session later | -1.90 |
| Sharpe, net of the cost model ($100M) | -2.94 |
| annual return, net of 5 bps | -4.58% |
| daily turnover | 29.6% |
| cost-model cost a year | 6.51% |
| long leg / short leg excess return a year | -0.53% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | 0.09 | -0.03 | 0.05 | 0.04 | 0.22 | 0.10 | 0.19 | -0.07 | -0.06 | -0.13 | -0.18 | -0.16 | 0.14 | 0.12 | -2.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.26 | -0.43 | -17.89% | 16.60% | 131.7% |
| 2 | -4.51 | -0.19 | -11.04% | 10.32% | 81.9% |
| 5 | -3.23 | -0.26 | -7.86% | 6.99% | 55.5% |
| 10 | -2.48 | -0.30 | -6.11% | 5.13% | 40.7% |
| 20 | -1.83 | -0.24 | -4.58% | 3.73% | 29.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | 0.34 | -0.27 | 0.03 | -0.09 | 0.16 | -0.31 | 0.01 | -0.18 | 0.19 | -0.18 | -0.04 | 0.04 | -0.16 | 0.06 | 0.21 | -0.30 | -0.11 | -0.14 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.26 | -1.89 | -3.71 |
| 2013 | -0.14 | 0.07 | -2.46 |
| 2014 | -0.22 | 0.39 | -1.44 |
| 2015 | -0.29 | 0.56 | -0.52 |
| 2016 | -0.30 | 0.31 | -1.11 |
| 2017 | -0.28 | -1.80 | -3.32 |
| 2018 | -0.15 | -0.29 | -2.46 |
| 2019 | -0.05 | -0.15 | -1.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.31 | -0.24 |
