# dx_cfo_exit_abrupt__h60_z

Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the intraday round's regex-prefiltered 8-Ks) known in the last h sessions [h=60, z].

Family D, catalogue idea EV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0071 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **0.24** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.67% / 0.96% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | 0.04 | -0.04 | -0.01 | -0.05 | 0.13 | 0.01 | 0.01 | 0.04 | -0.07 | -0.04 | -0.02 | -0.05 | 0.05 | 0.04 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.41 | 0.18% | 0.95% | 7.6% |
| 2 | 0.19 | 0.47 | 0.65% | 0.68% | 5.4% |
| 5 | 0.24 | 0.49 | 0.79% | 0.58% | 4.6% |
| 10 | 0.23 | 0.47 | 0.75% | 0.52% | 4.1% |
| 20 | 0.20 | 0.43 | 0.61% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.20 | 0.22 | 0.17 | 0.22 | 0.24 | 0.21 | 0.23 | 0.21 | 0.18 | 0.23 | 0.19 | 0.19 | 0.18 | 0.13 | 0.12 | 0.11 | 0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.28 | -0.28 | -0.47 |
| 2013 | 0.27 | -0.82 | -1.13 |
| 2014 | -0.20 | -0.89 | -1.20 |
| 2015 | 0.06 | 1.79 | 1.57 |
| 2016 | 0.25 | 1.12 | 0.87 |
| 2017 | 0.61 | 1.12 | 0.81 |
| 2018 | 0.43 | 0.51 | 0.24 |
| 2019 | 0.61 | 1.11 | 0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.27 | 0.09 |
