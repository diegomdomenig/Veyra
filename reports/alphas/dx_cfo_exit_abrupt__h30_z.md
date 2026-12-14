# dx_cfo_exit_abrupt__h30_z

Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the intraday round's regex-prefiltered 8-Ks) known in the last h sessions [h=30, z].

Family D, catalogue idea EV2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.60% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.05 | -0.03 | -0.00 | -0.04 | 0.11 | 0.02 | 0.02 | 0.06 | -0.09 | -0.08 | -0.07 | -0.07 | 0.05 | 0.04 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.10 | -1.79% | 1.40% | 11.1% |
| 2 | -0.00 | 0.27 | -0.01% | 0.79% | 6.3% |
| 5 | -0.00 | 0.26 | -0.01% | 0.65% | 5.2% |
| 10 | 0.05 | 0.30 | 0.14% | 0.54% | 4.3% |
| 20 | 0.17 | 0.42 | 0.44% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.08 | -0.02 | 0.17 | 0.17 | 0.33 | 0.11 | 0.32 | 0.35 | 0.17 | 0.10 | 0.22 | 0.10 | 0.09 | 0.11 | 0.30 | 0.25 | 0.20 | 0.22 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.70 | -0.71 | -0.96 |
| 2013 | -0.44 | -0.94 | -1.23 |
| 2014 | -0.28 | -1.32 | -1.64 |
| 2015 | -0.25 | 2.27 | 2.05 |
| 2016 | 0.26 | 1.65 | 1.42 |
| 2017 | -0.04 | 0.96 | 0.70 |
| 2018 | 0.31 | 0.11 | -0.16 |
| 2019 | 0.96 | 0.23 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.24 | -0.21 |
