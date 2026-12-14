# dx_segment_mix_shift__h126_z

Segment mix shift (a): change in the revenue share of the prior year's highest-margin business segment, both years from the same 10-K, held h sessions after it [h=126, z].

Family D, catalogue idea SG4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.22% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 9% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.04 | 0.03 | 0.02 | -0.07 | -0.05 | 0.07 | 0.01 | 0.06 | 0.03 | -0.00 | 0.09 | -0.00 | 0.05 | 0.03 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.10 | -1.63% | 1.98% | 15.7% |
| 2 | -0.04 | 0.19 | -0.11% | 0.36% | 2.8% |
| 5 | -0.07 | 0.15 | -0.18% | 0.32% | 2.6% |
| 10 | -0.11 | 0.10 | -0.30% | 0.31% | 2.4% |
| 20 | -0.15 | 0.06 | -0.40% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.16 | -0.13 | -0.07 | -0.26 | -0.16 | -0.11 | -0.09 | -0.06 | -0.02 | 0.01 | 0.01 | 0.09 | 0.07 | 0.01 | 0.02 | 0.14 | 0.13 | 0.09 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | -1.36 | -1.63 |
| 2013 | 0.59 | -0.59 | -0.84 |
| 2014 | 0.10 | 0.70 | 0.54 |
| 2015 | -0.09 | 0.37 | 0.09 |
| 2016 | -0.51 | 1.13 | 0.89 |
| 2017 | -0.41 | 1.03 | 0.75 |
| 2018 | 0.90 | 0.79 | 0.57 |
| 2019 | -0.78 | -0.40 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | -0.14 | -0.43 |
