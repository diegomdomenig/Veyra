# dx_penny_beat_quality__h252_z

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=252, z].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.28 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0041 / -2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.56 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.38% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.15 | -0.04 | 0.06 | 0.10 | 0.11 | -0.03 | -0.01 | 0.00 | -0.09 | -0.05 | -0.11 | -0.03 | 0.00 | 0.07 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.19 | -0.87% | 0.35% | 2.8% |
| 2 | -0.56 | -0.20 | -0.80% | 0.29% | 2.3% |
| 5 | -0.49 | -0.14 | -0.70% | 0.27% | 2.1% |
| 10 | -0.43 | -0.09 | -0.62% | 0.26% | 2.0% |
| 20 | -0.39 | -0.06 | -0.56% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.48 | 0.48 | 0.48 | 0.48 | 0.49 | 0.48 | 0.50 | 0.49 | 0.50 | 0.50 | 0.53 | 0.55 | 0.55 | 0.55 | 0.54 | 0.53 | 0.51 | 0.49 | 0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | -0.34 | -0.57 |
| 2013 | 0.78 | -1.18 | -1.53 |
| 2014 | 0.96 | 1.41 | 0.99 |
| 2015 | 0.39 | -1.60 | -1.98 |
| 2016 | -0.15 | -1.06 | -1.43 |
| 2017 | 0.88 | 2.26 | 1.89 |
| 2018 | 0.21 | 0.86 | 0.53 |
| 2019 | 0.34 | -0.44 | -0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.39 | 0.45 |
