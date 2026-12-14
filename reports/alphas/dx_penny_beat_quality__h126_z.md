# dx_penny_beat_quality__h126_z

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=126, z].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.18** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.54% / -0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | 0.16 | -0.05 | 0.03 | 0.10 | 0.11 | -0.07 | -0.01 | -0.04 | -0.10 | -0.06 | -0.07 | -0.05 | -0.01 | 0.06 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.17 | -0.44% | 0.45% | 3.6% |
| 2 | -0.24 | 0.16 | -0.35% | 0.35% | 2.8% |
| 5 | -0.20 | 0.17 | -0.29% | 0.31% | 2.5% |
| 10 | -0.18 | 0.17 | -0.27% | 0.29% | 2.3% |
| 20 | -0.20 | 0.15 | -0.29% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.57 | 0.56 | 0.55 | 0.55 | 0.55 | 0.58 | 0.59 | 0.59 | 0.58 | 0.58 | 0.59 | 0.63 | 0.63 | 0.62 | 0.62 | 0.60 | 0.60 | 0.59 | 0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.53 | 1.72 | 1.43 |
| 2013 | 1.02 | -1.19 | -1.57 |
| 2014 | 1.02 | 1.25 | 0.83 |
| 2015 | 0.70 | -0.70 | -1.05 |
| 2016 | 0.16 | -1.05 | -1.43 |
| 2017 | 0.91 | 2.08 | 1.69 |
| 2018 | -0.03 | 0.49 | 0.17 |
| 2019 | 0.39 | -0.52 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.49 | 0.56 |
