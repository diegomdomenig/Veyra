# dx_jev_mat_reversal__k2.0_rank

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=2.0, rank].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 14.0% |
| cost-model cost a year | 2.80% |
| long leg / short leg excess return a year | 0.34% / 0.55% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.13 | 0.04 | -0.04 | -0.01 | 0.05 | 0.07 | -0.32 | 0.04 | 0.00 | -0.01 | 0.01 | 0.03 | 0.03 | 0.06 | 0.13 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.51 | 0.07 | -21.74% | 21.76% | 172.7% |
| 2 | -3.28 | 0.02 | -8.04% | 7.83% | 62.2% |
| 5 | -1.92 | 0.23 | -3.94% | 4.17% | 33.1% |
| 10 | -1.14 | 0.39 | -2.15% | 2.63% | 20.9% |
| 20 | -0.63 | 0.49 | -1.13% | 1.77% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | 0.08 | -0.17 | -0.10 | 0.00 | -0.01 | 0.29 | 0.02 | 0.09 | -0.02 | 0.02 | -0.32 | -0.07 | 0.16 | 0.09 | 0.20 | 0.11 | 0.13 | 0.03 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.18 | -0.47 | -1.80 |
| 2013 | 0.35 | 1.61 | 0.11 |
| 2014 | 0.27 | 0.02 | -1.01 |
| 2015 | 0.15 | 0.02 | -1.09 |
| 2016 | -0.13 | 0.30 | -0.61 |
| 2017 | -0.55 | 1.12 | -0.10 |
| 2018 | 0.40 | 1.00 | -0.40 |
| 2019 | -0.32 | 0.72 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.21 | -0.01 |
