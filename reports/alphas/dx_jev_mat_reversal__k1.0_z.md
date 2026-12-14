# dx_jev_mat_reversal__k1.0_z

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=1.0, z].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 22.1% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year | 0.34% / 1.44% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | 0.05 | -0.09 | -0.06 | 0.04 | -0.27 | -0.48 | -0.15 | -0.06 | 0.10 | 0.18 | 0.16 | 0.18 | -0.02 | 0.36 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.20 | 0.59 | -18.46% | 19.97% | 158.5% |
| 2 | -2.68 | 0.78 | -7.11% | 8.92% | 70.8% |
| 5 | -1.31 | 0.92 | -3.38% | 5.50% | 43.6% |
| 10 | -0.72 | 0.86 | -1.86% | 3.86% | 30.6% |
| 20 | -0.47 | 0.65 | -1.27% | 2.79% | 22.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.05 | 0.03 | 0.32 | -0.08 | 0.12 | 0.18 | 0.21 | 0.17 | 0.04 | 0.04 | 0.08 | 0.20 | 0.08 | 0.05 | 0.10 | -0.03 | 0.21 | 0.03 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.28 | 1.41 | 0.09 |
| 2013 | 0.62 | 1.19 | -0.21 |
| 2014 | 0.45 | -0.57 | -1.47 |
| 2015 | 0.07 | -0.27 | -1.17 |
| 2016 | -0.08 | 1.06 | -0.05 |
| 2017 | 0.27 | 1.36 | 0.09 |
| 2018 | 0.57 | 0.67 | -0.60 |
| 2019 | 0.37 | 1.31 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.21 | 0.36 |
