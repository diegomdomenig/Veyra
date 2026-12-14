# dx_cfo_exit_abrupt__h30_z

Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the intraday round's regex-prefiltered 8-Ks) known in the last h sessions [h=30, z].

Family D, catalogue idea EV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0060 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | 0.44% / 1.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | 0.05 | -0.04 | -0.02 | -0.05 | 0.13 | 0.01 | 0.00 | 0.05 | -0.08 | -0.05 | -0.01 | -0.06 | 0.06 | 0.04 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.34 | -0.36% | 1.66% | 13.2% |
| 2 | 0.14 | 0.45 | 0.64% | 1.12% | 8.9% |
| 5 | 0.22 | 0.49 | 0.91% | 0.90% | 7.2% |
| 10 | 0.23 | 0.49 | 0.87% | 0.74% | 5.8% |
| 20 | 0.23 | 0.48 | 0.76% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.07 | 0.08 | 0.07 | 0.00 | -0.00 | 0.04 | 0.04 | 0.00 | -0.01 | -0.05 | -0.06 | -0.06 | 0.01 | 0.01 | -0.08 | -0.10 | -0.10 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -0.59 | -0.78 |
| 2013 | -0.20 | -1.02 | -1.33 |
| 2014 | -0.34 | -0.65 | -0.95 |
| 2015 | -0.42 | 2.62 | 2.38 |
| 2016 | -0.20 | 1.02 | 0.78 |
| 2017 | 0.71 | 0.99 | 0.68 |
| 2018 | 0.28 | 0.28 | 0.02 |
| 2019 | 0.43 | 1.11 | 0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.05 | -0.01 |
