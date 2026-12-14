# dx_jev_mat_reversal__k1.0_rank

On sessions with |market-model residual| > k x its 63-session sigma: minus the residual when no Jev article of materiality >= 2 and no 8-K is known that session; plus the residual when material articles' Jev direction agrees with it; else 0 [k=1.0, rank].

Family D, catalogue idea NW2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **-0.60** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 22.9% |
| cost-model cost a year | 4.34% |
| long leg / short leg excess return a year | 0.60% / 1.15% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.28 | 0.02 | -0.07 | -0.05 | 0.05 | -0.28 | -0.49 | -0.14 | -0.08 | 0.10 | 0.18 | 0.17 | 0.19 | -0.03 | 0.37 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.55 | 0.84 | -18.03% | 19.77% | 156.9% |
| 2 | -3.25 | 0.96 | -7.14% | 8.99% | 71.4% |
| 5 | -1.64 | 1.08 | -3.56% | 5.65% | 44.8% |
| 10 | -0.92 | 1.00 | -2.04% | 4.00% | 31.7% |
| 20 | -0.60 | 0.75 | -1.40% | 2.88% | 22.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.09 | 0.06 | 0.29 | -0.05 | 0.14 | 0.19 | 0.25 | 0.20 | 0.05 | 0.08 | 0.10 | 0.20 | -0.01 | -0.01 | 0.07 | -0.07 | 0.18 | 0.07 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.22 | 1.84 | 0.26 |
| 2013 | 0.53 | 1.53 | -0.23 |
| 2014 | 0.52 | -0.45 | -1.59 |
| 2015 | 0.13 | -0.37 | -1.52 |
| 2016 | 0.04 | 0.91 | -0.33 |
| 2017 | 0.18 | 1.26 | -0.26 |
| 2018 | 0.46 | 0.45 | -1.01 |
| 2019 | 0.39 | 1.64 | 0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.24 | 0.36 |
