# dx_hf_crowding_unwind__w10_z

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 10-session book-return z, on high-VIX sessions only [w=10, z].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 2.61 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | 0.33% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | -0.24 | 0.10 | -0.09 | 0.01 | -0.21 | 0.14 | -0.22 | 0.05 | 0.18 | 0.05 | 0.22 | 0.03 | -0.13 | 0.19 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.94 | -1.74% | 3.33% | 26.4% |
| 2 | -0.04 | 0.68 | -0.09% | 1.34% | 10.7% |
| 5 | -0.07 | 0.46 | -0.16% | 0.90% | 7.2% |
| 10 | -0.06 | 0.37 | -0.13% | 0.65% | 5.2% |
| 20 | 0.01 | 0.37 | 0.02% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.53 | 0.27 | 0.18 | 0.21 | 0.14 | 0.13 | 0.03 | 0.09 | 0.29 | 0.23 | 0.14 | 0.15 | 0.34 | 0.21 | 0.09 | -0.09 | -0.07 | -0.11 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.69 | 0.12 | -0.18 |
| 2013 | 0.55 | -0.64 | -1.09 |
| 2014 | 0.95 | 0.92 | 0.50 |
| 2015 | 0.40 | 0.17 | -0.25 |
| 2016 | 0.16 | 1.27 | 1.04 |
| 2017 | -0.52 | -0.12 | -0.43 |
| 2018 | 0.60 | 1.31 | 0.84 |
| 2019 | 0.23 | -0.74 | -1.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.38 | 0.44 |
