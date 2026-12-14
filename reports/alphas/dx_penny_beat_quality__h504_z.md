# dx_penny_beat_quality__h504_z

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=504, z].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 1.7% |
| cost-model cost a year | 0.26% |
| long leg / short leg excess return a year | 0.44% / -0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | 0.18 | -0.04 | 0.04 | 0.12 | 0.18 | -0.03 | 0.07 | -0.03 | -0.10 | -0.09 | -0.11 | -0.07 | 0.04 | 0.09 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.03 | -0.48% | 0.28% | 2.2% |
| 2 | -0.34 | 0.05 | -0.42% | 0.24% | 1.9% |
| 5 | -0.29 | 0.08 | -0.36% | 0.23% | 1.8% |
| 10 | -0.27 | 0.10 | -0.33% | 0.22% | 1.7% |
| 20 | -0.26 | 0.11 | -0.31% | 0.21% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.35 | 0.35 | 0.36 | 0.36 | 0.37 | 0.38 | 0.37 | 0.36 | 0.36 | 0.38 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.40 | 0.38 | 0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 1.75 | 1.48 |
| 2013 | 0.74 | -0.85 | -1.19 |
| 2014 | 0.85 | 1.09 | 0.66 |
| 2015 | 0.43 | -1.21 | -1.61 |
| 2016 | -0.19 | -0.61 | -1.00 |
| 2017 | 0.36 | 1.41 | 1.02 |
| 2018 | 0.12 | 0.19 | -0.13 |
| 2019 | 0.22 | -0.55 | -0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.39 | 0.24 |
