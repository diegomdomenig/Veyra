# dx_hf_crowding_unwind__w21_z

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 21-session book-return z, on high-VIX sessions only [w=21, z].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year | 0.98% / 0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.17 | 0.09 | -0.06 | -0.04 | -0.14 | 0.18 | -0.15 | 0.08 | 0.13 | 0.05 | 0.15 | 0.02 | -0.09 | 0.12 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.98 | -1.20% | 2.71% | 21.5% |
| 2 | 0.26 | 0.83 | 0.56% | 1.01% | 8.0% |
| 5 | 0.22 | 0.67 | 0.48% | 0.72% | 5.7% |
| 10 | 0.22 | 0.60 | 0.47% | 0.55% | 4.4% |
| 20 | 0.25 | 0.58 | 0.51% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.40 | 0.39 | 0.33 | 0.14 | 0.04 | 0.16 | 0.15 | 0.10 | 0.16 | 0.10 | 0.07 | -0.06 | -0.02 | -0.03 | 0.06 | 0.06 | 0.09 | 0.20 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.02 | 0.22 | -0.23 |
| 2013 | 0.64 | 0.56 | -0.18 |
| 2014 | 1.09 | 2.08 | 1.45 |
| 2015 | 0.29 | 1.01 | 0.24 |
| 2016 | 0.53 | 2.03 | 1.64 |
| 2017 | -0.21 | 0.05 | -0.38 |
| 2018 | 0.70 | 1.58 | 0.78 |
| 2019 | -0.53 | -1.30 | -1.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.38 | 0.44 |
