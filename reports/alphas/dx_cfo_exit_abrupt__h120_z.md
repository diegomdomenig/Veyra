# dx_cfo_exit_abrupt__h120_z

Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the intraday round's regex-prefiltered 8-Ks) known in the last h sessions [h=120, z].

Family D, catalogue idea EV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0054 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year | 0.49% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.03 | -0.00 | -0.02 | -0.07 | 0.16 | -0.00 | 0.03 | 0.07 | -0.09 | -0.06 | -0.03 | -0.04 | 0.05 | 0.05 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.41 | 0.30% | 0.60% | 4.7% |
| 2 | 0.17 | 0.42 | 0.48% | 0.46% | 3.6% |
| 5 | 0.15 | 0.39 | 0.43% | 0.41% | 3.3% |
| 10 | 0.13 | 0.36 | 0.37% | 0.38% | 3.0% |
| 20 | 0.12 | 0.33 | 0.32% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.13 | 0.14 | 0.13 | 0.14 | 0.17 | 0.18 | 0.19 | 0.13 | 0.12 | 0.11 | 0.10 | 0.10 | 0.12 | 0.10 | 0.12 | 0.13 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.35 | -0.44 | -0.64 |
| 2013 | -0.03 | -1.43 | -1.72 |
| 2014 | 0.19 | -0.50 | -0.82 |
| 2015 | -0.14 | 2.99 | 2.75 |
| 2016 | -0.23 | 0.60 | 0.35 |
| 2017 | 0.19 | 0.72 | 0.41 |
| 2018 | 0.55 | -0.08 | -0.35 |
| 2019 | 0.60 | 1.38 | 1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.16 | 0.01 |
