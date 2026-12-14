# dx_jev_mat_reversal__k1.5_z

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=1.5, z].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 17.5% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year | 0.46% / 0.80% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | 0.09 | -0.10 | -0.03 | 0.06 | -0.11 | -0.43 | -0.07 | -0.03 | 0.03 | 0.09 | 0.12 | 0.09 | 0.01 | 0.24 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.73 | 0.05 | -21.07% | 20.97% | 166.4% |
| 2 | -3.36 | 0.19 | -8.05% | 8.26% | 65.6% |
| 5 | -1.76 | 0.48 | -3.89% | 4.69% | 37.2% |
| 10 | -0.98 | 0.59 | -2.11% | 3.14% | 24.9% |
| 20 | -0.55 | 0.57 | -1.20% | 2.20% | 17.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | 0.01 | 0.01 | 0.11 | -0.04 | 0.27 | 0.28 | 0.10 | 0.11 | 0.09 | 0.11 | -0.23 | 0.14 | 0.08 | -0.06 | 0.17 | -0.13 | 0.20 | 0.12 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.02 | 1.23 | -0.13 |
| 2013 | 0.30 | 0.61 | -0.80 |
| 2014 | 0.34 | -0.93 | -1.81 |
| 2015 | 0.18 | -0.23 | -1.21 |
| 2016 | -0.58 | 0.39 | -0.64 |
| 2017 | -0.39 | 2.22 | 0.90 |
| 2018 | 0.31 | 0.76 | -0.63 |
| 2019 | -0.07 | 1.60 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.28 | -0.04 |
