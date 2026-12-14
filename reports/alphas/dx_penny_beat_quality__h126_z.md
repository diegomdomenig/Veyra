# dx_penny_beat_quality__h126_z

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=126, z].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.75 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.50% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.14 | -0.05 | 0.03 | 0.10 | 0.10 | -0.06 | -0.02 | -0.02 | -0.09 | -0.06 | -0.07 | -0.05 | -0.02 | 0.06 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.04 | -0.76% | 0.47% | 3.7% |
| 2 | -0.41 | -0.03 | -0.64% | 0.36% | 2.9% |
| 5 | -0.36 | 0.00 | -0.56% | 0.33% | 2.6% |
| 10 | -0.34 | 0.01 | -0.53% | 0.31% | 2.4% |
| 20 | -0.36 | -0.02 | -0.55% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.58 | 0.59 | 0.58 | 0.57 | 0.59 | 0.59 | 0.61 | 0.60 | 0.60 | 0.60 | 0.62 | 0.65 | 0.63 | 0.64 | 0.64 | 0.60 | 0.59 | 0.58 | 0.58 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.67 | -0.37 | -0.62 |
| 2013 | 1.03 | -1.19 | -1.57 |
| 2014 | 1.02 | 1.24 | 0.82 |
| 2015 | 0.70 | -0.69 | -1.05 |
| 2016 | 0.16 | -1.04 | -1.42 |
| 2017 | 0.91 | 2.08 | 1.69 |
| 2018 | -0.06 | 0.50 | 0.18 |
| 2019 | 0.51 | -0.12 | -0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.50 | 0.58 |
