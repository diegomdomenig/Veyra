# dx_jev_mat_reversal

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=1.5, rank].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0126 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 17.8% |
| cost-model cost a year | 3.44% |
| long leg / short leg excess return a year | 0.53% / 0.78% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.24 | 0.07 | -0.08 | -0.02 | 0.06 | -0.10 | -0.44 | -0.06 | -0.04 | 0.02 | 0.09 | 0.12 | 0.09 | 0.01 | 0.24 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.96 | 0.35 | -20.29% | 21.08% | 167.3% |
| 2 | -3.57 | 0.32 | -7.82% | 8.26% | 65.6% |
| 5 | -1.89 | 0.55 | -3.86% | 4.73% | 37.6% |
| 10 | -1.06 | 0.66 | -2.12% | 3.19% | 25.3% |
| 20 | -0.59 | 0.64 | -1.19% | 2.24% | 17.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | 0.03 | 0.08 | 0.20 | 0.02 | 0.28 | 0.33 | 0.16 | 0.14 | 0.10 | 0.17 | -0.14 | 0.21 | 0.06 | -0.05 | 0.16 | -0.17 | 0.21 | 0.12 | -0.34 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.80 | 1.39 | -0.12 |
| 2013 | 0.38 | 0.79 | -0.78 |
| 2014 | 0.40 | -0.86 | -1.88 |
| 2015 | 0.19 | -0.17 | -1.29 |
| 2016 | -0.55 | 0.28 | -0.77 |
| 2017 | -0.57 | 2.38 | 0.94 |
| 2018 | 0.28 | 0.70 | -0.78 |
| 2019 | -0.27 | 1.59 | 0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.29 | -0.06 |
