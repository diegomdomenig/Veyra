# dx_macro_shock_diffusion__w1_z

Macro shock diffusion: 252-session beta of SIC2-relative return on rates, oil, credit, dollar and gold ETF returns x the factor's 1-session return, z-scored and averaged [w=1, z].

Family D, catalogue idea R1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.16 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, best half-life | -0.36 |
| **Sharpe, net of 5 bps/side** | **-1.63** |
| Sharpe, net, traded one session later | -1.70 |
| Sharpe, net of the cost model ($100M) | -2.81 |
| annual return, net of 5 bps | -5.07% |
| daily turnover | 29.3% |
| cost-model cost a year | 7.41% |
| long leg / short leg excess return a year | -1.06% / -0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | 0.07 | -0.02 | 0.07 | 0.05 | 0.23 | 0.11 | 0.19 | -0.07 | -0.07 | -0.14 | -0.17 | -0.17 | 0.15 | 0.13 | -1.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.11 | -0.56 | -18.85% | 16.91% | 134.2% |
| 2 | -3.85 | -0.40 | -11.65% | 10.19% | 80.9% |
| 5 | -2.80 | -0.43 | -8.44% | 6.90% | 54.8% |
| 10 | -2.18 | -0.44 | -6.67% | 5.08% | 40.3% |
| 20 | -1.63 | -0.36 | -5.07% | 3.69% | 29.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | 0.30 | -0.24 | 0.09 | -0.10 | 0.09 | -0.29 | -0.01 | -0.15 | 0.19 | -0.14 | -0.10 | 0.03 | -0.17 | 0.04 | 0.20 | -0.33 | -0.07 | -0.13 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.76 | -1.63 | -3.06 |
| 2013 | -0.17 | -0.11 | -2.20 |
| 2014 | -0.29 | 0.56 | -0.92 |
| 2015 | -0.23 | 0.41 | -0.44 |
| 2016 | -0.22 | 0.07 | -1.04 |
| 2017 | -0.35 | -2.03 | -3.18 |
| 2018 | -0.15 | -0.13 | -1.97 |
| 2019 | -0.14 | -0.64 | -1.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.37 | -0.32 |
