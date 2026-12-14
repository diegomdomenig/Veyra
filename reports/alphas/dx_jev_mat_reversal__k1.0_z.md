# dx_jev_mat_reversal__k1.0_z

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=1.0, z].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0145 / 3.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 22.0% |
| cost-model cost a year | 4.94% |
| long leg / short leg excess return a year | 0.31% / 1.50% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | 0.05 | -0.09 | -0.06 | 0.04 | -0.25 | -0.48 | -0.15 | -0.06 | 0.09 | 0.17 | 0.16 | 0.17 | -0.01 | 0.35 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.99 | 0.56 | -18.51% | 20.00% | 158.7% |
| 2 | -2.63 | 0.71 | -7.19% | 8.88% | 70.5% |
| 5 | -1.28 | 0.87 | -3.40% | 5.47% | 43.4% |
| 10 | -0.69 | 0.84 | -1.84% | 3.83% | 30.4% |
| 20 | -0.44 | 0.65 | -1.21% | 2.77% | 22.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.05 | 0.01 | 0.32 | -0.09 | 0.13 | 0.18 | 0.20 | 0.17 | 0.05 | 0.03 | 0.08 | 0.20 | 0.08 | 0.06 | 0.12 | -0.03 | 0.19 | 0.01 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.30 | 1.41 | 0.12 |
| 2013 | 0.59 | 1.13 | -0.23 |
| 2014 | 0.47 | -0.58 | -1.44 |
| 2015 | 0.04 | -0.24 | -1.12 |
| 2016 | -0.11 | 1.02 | -0.06 |
| 2017 | 0.26 | 1.47 | 0.23 |
| 2018 | 0.60 | 0.71 | -0.55 |
| 2019 | 0.37 | 1.29 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.19 | 0.37 |
