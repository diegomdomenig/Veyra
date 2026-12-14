# dx_penny_beat_quality__h252_z

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=252, z].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.29% |
| long leg / short leg excess return a year | 0.49% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | 0.17 | -0.04 | 0.06 | 0.10 | 0.12 | -0.03 | 0.02 | -0.02 | -0.09 | -0.05 | -0.12 | -0.04 | 0.01 | 0.07 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.04 | -0.51% | 0.33% | 2.6% |
| 2 | -0.34 | 0.04 | -0.45% | 0.27% | 2.2% |
| 5 | -0.28 | 0.09 | -0.36% | 0.25% | 2.0% |
| 10 | -0.22 | 0.14 | -0.28% | 0.24% | 1.9% |
| 20 | -0.17 | 0.18 | -0.23% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.46 | 0.46 | 0.46 | 0.46 | 0.47 | 0.48 | 0.49 | 0.48 | 0.48 | 0.50 | 0.53 | 0.54 | 0.53 | 0.53 | 0.52 | 0.51 | 0.50 | 0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 1.75 | 1.48 |
| 2013 | 0.78 | -1.21 | -1.55 |
| 2014 | 0.95 | 1.48 | 1.05 |
| 2015 | 0.40 | -1.52 | -1.90 |
| 2016 | -0.15 | -1.10 | -1.47 |
| 2017 | 0.88 | 2.20 | 1.83 |
| 2018 | 0.22 | 0.81 | 0.48 |
| 2019 | 0.36 | -0.46 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.39 | 0.44 |
