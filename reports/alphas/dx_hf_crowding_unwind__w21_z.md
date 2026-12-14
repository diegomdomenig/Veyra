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
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year | 0.98% / 0.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | -0.17 | 0.08 | -0.06 | -0.03 | -0.14 | 0.18 | -0.15 | 0.08 | 0.13 | 0.05 | 0.15 | 0.02 | -0.09 | 0.12 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 1.00 | -1.15% | 2.71% | 21.5% |
| 2 | 0.26 | 0.84 | 0.58% | 1.01% | 8.0% |
| 5 | 0.23 | 0.67 | 0.49% | 0.71% | 5.7% |
| 10 | 0.23 | 0.60 | 0.49% | 0.55% | 4.3% |
| 20 | 0.25 | 0.58 | 0.52% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.41 | 0.38 | 0.33 | 0.14 | 0.03 | 0.16 | 0.16 | 0.10 | 0.15 | 0.11 | 0.08 | -0.05 | -0.01 | -0.03 | 0.07 | 0.05 | 0.09 | 0.21 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.00 | 0.17 | -0.28 |
| 2013 | 0.63 | 0.47 | -0.26 |
| 2014 | 1.09 | 2.08 | 1.45 |
| 2015 | 0.29 | 1.05 | 0.29 |
| 2016 | 0.53 | 2.05 | 1.67 |
| 2017 | -0.27 | 0.06 | -0.37 |
| 2018 | 0.71 | 1.57 | 0.79 |
| 2019 | -0.51 | -1.22 | -1.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.38 | 0.44 |
