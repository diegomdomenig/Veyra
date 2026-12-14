# dx_macro_shock_diffusion__w6_rank

Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, credit, dollar and gold ETF returns x the factor's 6-session return, z-scored and averaged [w=6, rank].

Family D, catalogue idea R1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 14.6% |
| cost-model cost a year | 2.82% |
| long leg / short leg excess return a year | 0.12% / 0.61% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | 0.03 | 0.01 | 0.05 | -0.00 | 0.13 | 0.18 | 0.09 | -0.04 | -0.05 | -0.14 | -0.13 | -0.14 | 0.08 | 0.09 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.84 | 0.38 | -7.12% | 7.81% | 62.0% |
| 2 | -1.52 | 0.33 | -3.88% | 4.47% | 35.5% |
| 5 | -1.02 | 0.33 | -2.64% | 3.24% | 25.7% |
| 10 | -0.69 | 0.35 | -1.81% | 2.48% | 19.7% |
| 20 | -0.51 | 0.28 | -1.34% | 1.83% | 14.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.20 | -0.06 | -0.12 | -0.12 | -0.19 | 0.04 | -0.13 | 0.09 | 0.10 | -0.05 | 0.02 | -0.04 | -0.09 | -0.20 | -0.40 | -0.45 | -0.35 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.53 | -0.16 | -1.38 |
| 2013 | 0.09 | 0.02 | -1.18 |
| 2014 | -0.40 | 1.83 | 1.12 |
| 2015 | 0.38 | 1.42 | 0.98 |
| 2016 | 0.50 | 0.18 | -0.45 |
| 2017 | -0.05 | -1.98 | -3.03 |
| 2018 | 0.17 | 0.28 | -0.79 |
| 2019 | -0.21 | -0.29 | -1.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.03 | -0.14 |
