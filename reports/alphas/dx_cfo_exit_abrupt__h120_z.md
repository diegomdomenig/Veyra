# dx_cfo_exit_abrupt__h120_z

Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the intraday round's regex-prefiltered 8-Ks) known in the last h sessions [h=120, z].

Family D, catalogue idea EV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.48** |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.38% / 1.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.04 | -0.01 | -0.01 | -0.04 | 0.17 | 0.02 | 0.06 | 0.08 | -0.10 | -0.08 | -0.06 | -0.06 | 0.05 | 0.05 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.69 | 0.95% | 0.57% | 4.5% |
| 2 | 0.46 | 0.73 | 1.17% | 0.44% | 3.5% |
| 5 | 0.47 | 0.72 | 1.18% | 0.39% | 3.1% |
| 10 | 0.47 | 0.71 | 1.16% | 0.36% | 2.9% |
| 20 | 0.48 | 0.72 | 1.14% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.11 | 0.13 | 0.12 | 0.14 | 0.18 | 0.20 | 0.20 | 0.16 | 0.13 | 0.13 | 0.12 | 0.13 | 0.14 | 0.15 | 0.15 | 0.17 | 0.15 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.39 | 1.07 | 0.85 |
| 2013 | -0.03 | -1.22 | -1.47 |
| 2014 | 0.19 | -0.23 | -0.53 |
| 2015 | -0.14 | 2.59 | 2.37 |
| 2016 | -0.23 | 0.82 | 0.59 |
| 2017 | 0.19 | 0.47 | 0.19 |
| 2018 | 0.55 | 0.03 | -0.21 |
| 2019 | 0.60 | 1.50 | 1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.15 | -0.00 |
