# dx_penny_beat_quality

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=252, rank].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.35% / -0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.15 | -0.04 | 0.06 | 0.10 | 0.10 | -0.02 | -0.01 | -0.01 | -0.07 | -0.05 | -0.12 | -0.04 | 0.00 | 0.07 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.10 | -0.72% | 0.34% | 2.7% |
| 2 | -0.46 | -0.09 | -0.66% | 0.29% | 2.3% |
| 5 | -0.39 | -0.04 | -0.56% | 0.27% | 2.1% |
| 10 | -0.34 | 0.01 | -0.48% | 0.26% | 2.0% |
| 20 | -0.31 | 0.03 | -0.44% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.44 | 0.45 | 0.45 | 0.46 | 0.47 | 0.46 | 0.47 | 0.47 | 0.47 | 0.48 | 0.50 | 0.53 | 0.53 | 0.52 | 0.52 | 0.50 | 0.48 | 0.46 | 0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | -0.35 | -0.59 |
| 2013 | 0.78 | -1.23 | -1.57 |
| 2014 | 0.91 | 1.67 | 1.25 |
| 2015 | 0.32 | -1.32 | -1.70 |
| 2016 | -0.16 | -0.87 | -1.24 |
| 2017 | 0.87 | 2.19 | 1.82 |
| 2018 | 0.14 | 0.82 | 0.48 |
| 2019 | 0.34 | -0.10 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.34 | 0.42 |
