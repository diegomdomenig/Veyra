# dx_cfo_exit_abrupt__h60_z

Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the intraday round's regex-prefiltered 8-Ks) known in the last h sessions [h=60, z].

Family D, catalogue idea EV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.52** |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.61% / 1.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.04 | -0.03 | -0.02 | -0.04 | 0.14 | 0.03 | 0.03 | 0.06 | -0.08 | -0.06 | -0.05 | -0.06 | 0.05 | 0.04 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.63 | 0.82% | 0.93% | 7.4% |
| 2 | 0.43 | 0.71 | 1.35% | 0.66% | 5.2% |
| 5 | 0.50 | 0.76 | 1.53% | 0.56% | 4.5% |
| 10 | 0.52 | 0.77 | 1.51% | 0.50% | 4.0% |
| 20 | 0.52 | 0.77 | 1.40% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.20 | 0.23 | 0.17 | 0.23 | 0.25 | 0.23 | 0.23 | 0.23 | 0.20 | 0.26 | 0.21 | 0.23 | 0.22 | 0.19 | 0.17 | 0.15 | 0.14 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.35 | 1.27 | 1.03 |
| 2013 | 0.27 | -1.05 | -1.33 |
| 2014 | -0.20 | -0.74 | -1.02 |
| 2015 | 0.06 | 2.17 | 1.96 |
| 2016 | 0.25 | 1.01 | 0.78 |
| 2017 | 0.61 | 1.00 | 0.71 |
| 2018 | 0.43 | 0.52 | 0.27 |
| 2019 | 0.61 | 1.32 | 1.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.24 | 0.07 |
