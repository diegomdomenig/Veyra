# dx_hf_crowding_unwind__w10_z

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 10-session book-return z, on high-VIX sessions only [w=10, z].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 2.56 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 80% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.34% / 0.41% |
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
| 0 | -0.96 | 0.93 | -1.74% | 3.33% | 26.4% |
| 2 | -0.03 | 0.68 | -0.08% | 1.34% | 10.7% |
| 5 | -0.07 | 0.46 | -0.15% | 0.90% | 7.1% |
| 10 | -0.06 | 0.36 | -0.13% | 0.65% | 5.2% |
| 20 | 0.01 | 0.36 | 0.01% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.53 | 0.28 | 0.18 | 0.22 | 0.14 | 0.12 | 0.03 | 0.09 | 0.29 | 0.23 | 0.14 | 0.15 | 0.34 | 0.21 | 0.09 | -0.10 | -0.07 | -0.11 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.67 | 0.12 | -0.18 |
| 2013 | 0.54 | -0.65 | -1.09 |
| 2014 | 0.96 | 0.95 | 0.52 |
| 2015 | 0.40 | 0.16 | -0.25 |
| 2016 | 0.16 | 1.28 | 1.04 |
| 2017 | -0.61 | -0.11 | -0.42 |
| 2018 | 0.60 | 1.28 | 0.82 |
| 2019 | 0.21 | -0.76 | -1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.36 | 0.44 |
