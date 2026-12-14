# dx_penny_beat_quality__h504_z

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=504, z].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0036 / -1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | -0.09 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.39% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.15 | -0.04 | 0.05 | 0.12 | 0.16 | -0.02 | 0.04 | -0.00 | -0.10 | -0.08 | -0.11 | -0.06 | 0.03 | 0.08 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.17 | -0.77% | 0.30% | 2.4% |
| 2 | -0.52 | -0.15 | -0.70% | 0.26% | 2.0% |
| 5 | -0.47 | -0.11 | -0.63% | 0.24% | 1.9% |
| 10 | -0.44 | -0.09 | -0.59% | 0.23% | 1.9% |
| 20 | -0.43 | -0.09 | -0.58% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.37 | 0.37 | 0.38 | 0.39 | 0.39 | 0.38 | 0.40 | 0.38 | 0.39 | 0.38 | 0.41 | 0.43 | 0.43 | 0.43 | 0.42 | 0.41 | 0.39 | 0.38 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | -0.34 | -0.57 |
| 2013 | 0.75 | -0.79 | -1.14 |
| 2014 | 0.84 | 1.25 | 0.82 |
| 2015 | 0.44 | -1.30 | -1.69 |
| 2016 | -0.17 | -0.32 | -0.70 |
| 2017 | 0.35 | 1.46 | 1.07 |
| 2018 | 0.09 | 0.29 | -0.03 |
| 2019 | 0.25 | -0.55 | -0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.39 | 0.26 |
