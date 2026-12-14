# dx_segment_mix_shift__h63_z

Segment mix shift (a): change in the revenue share of the prior year's highest-margin business segment, both years from the same 10-K, held h sessions after it [h=63, z].

Family D, catalogue idea SG4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.54% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.02 | 0.04 | 0.05 | -0.07 | -0.01 | 0.06 | 0.02 | 0.08 | 0.02 | -0.03 | 0.07 | -0.02 | 0.06 | 0.03 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.04 | -3.02% | 2.63% | 20.9% |
| 2 | 0.10 | 0.35 | 0.23% | 0.35% | 2.8% |
| 5 | 0.04 | 0.28 | 0.10% | 0.32% | 2.5% |
| 10 | -0.05 | 0.18 | -0.11% | 0.31% | 2.4% |
| 20 | -0.10 | 0.12 | -0.25% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.67 | -0.32 | -0.43 | -0.36 | -0.31 | -0.38 | -0.47 | -0.10 | -0.02 | -0.13 | -0.18 | 0.06 | -0.13 | -0.31 | -0.28 | -0.12 | -0.43 | -0.44 | -0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -1.54 | -1.82 |
| 2013 | 1.21 | -0.36 | -0.62 |
| 2014 | -0.83 | 0.86 | 0.65 |
| 2015 | -0.63 | 1.29 | 1.00 |
| 2016 | -1.64 | 0.51 | 0.28 |
| 2017 | -0.42 | 1.51 | 1.20 |
| 2018 | 0.13 | 1.43 | 1.19 |
| 2019 | -1.00 | -0.28 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 1.46 | -0.59 |
