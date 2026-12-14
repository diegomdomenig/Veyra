# dx_segment_mix_shift__h252_z

Segment mix shift (a): change in the revenue share of the prior year's highest-margin business segment, both years from the same 10-K, held h sessions after it [h=252, z].

Family D, catalogue idea SG4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.24% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 18% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.01 | 0.02 | 0.03 | -0.05 | -0.01 | 0.08 | 0.03 | 0.05 | 0.04 | -0.03 | 0.04 | -0.05 | 0.07 | 0.02 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | -0.65 | -2.77% | 0.46% | 3.7% |
| 2 | -0.13 | 0.09 | -0.33% | 0.31% | 2.5% |
| 5 | -0.14 | 0.07 | -0.37% | 0.30% | 2.4% |
| 10 | -0.16 | 0.05 | -0.41% | 0.29% | 2.3% |
| 20 | -0.17 | 0.04 | -0.43% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.17 | -0.15 | -0.14 | -0.16 | -0.17 | -0.19 | -0.18 | -0.18 | -0.14 | -0.12 | -0.10 | -0.08 | -0.08 | -0.11 | -0.09 | -0.10 | -0.14 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | -1.44 | -1.67 |
| 2013 | -0.01 | -0.45 | -0.67 |
| 2014 | 0.57 | 0.62 | 0.47 |
| 2015 | 0.06 | 0.90 | 0.66 |
| 2016 | -0.30 | 0.06 | -0.16 |
| 2017 | -0.53 | 0.75 | 0.50 |
| 2018 | -0.39 | 0.62 | 0.40 |
| 2019 | -0.70 | -0.18 | -0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.07 | -0.27 |
