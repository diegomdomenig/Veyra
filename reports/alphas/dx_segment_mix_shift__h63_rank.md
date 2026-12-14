# dx_segment_mix_shift__h63_rank

Segment mix shift (a): change in the revenue share of the prior year's highest-margin business segment, both years from the same 10-K, held h sessions after it [h=63, rank].

Family D, catalogue idea SG4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -0.91 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.76% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.02 | -0.02 | 0.07 | -0.07 | -0.02 | 0.04 | 0.02 | 0.04 | 0.02 | -0.02 | 0.06 | -0.04 | 0.01 | 0.02 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.17 | -3.75% | 2.62% | 20.8% |
| 2 | -0.03 | 0.26 | -0.05% | 0.32% | 2.5% |
| 5 | -0.05 | 0.23 | -0.10% | 0.29% | 2.3% |
| 10 | -0.09 | 0.18 | -0.18% | 0.28% | 2.2% |
| 20 | -0.15 | 0.12 | -0.30% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.41 | -0.28 | -0.48 | -0.45 | -0.44 | -0.42 | -0.44 | -0.06 | -0.02 | -0.05 | -0.20 | -0.06 | -0.25 | -0.30 | -0.27 | -0.29 | -0.51 | -0.36 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | -2.09 | -2.37 |
| 2013 | 0.91 | 0.13 | -0.19 |
| 2014 | -0.47 | 0.80 | 0.49 |
| 2015 | -0.14 | 0.81 | 0.48 |
| 2016 | -1.20 | 0.54 | 0.30 |
| 2017 | -0.92 | 1.70 | 1.39 |
| 2018 | 0.15 | 1.98 | 1.69 |
| 2019 | -1.51 | -0.49 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 1.29 | -0.11 |
