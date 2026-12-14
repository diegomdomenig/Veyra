# dx_penny_beat_quality__h504_rank

Penny beats with poor earnings quality: -1 for 0-1 cent beats with top-tercile accruals, +1 for misses of up to 1 cent with bottom-tercile accruals, summed over releases in the last h sessions [h=504, rank].

Family D, catalogue idea EA14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | 0.00 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | 0.21% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.15 | -0.04 | 0.05 | 0.12 | 0.17 | -0.02 | 0.05 | -0.02 | -0.09 | -0.10 | -0.13 | -0.08 | 0.03 | 0.08 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.08 | -0.63% | 0.29% | 2.3% |
| 2 | -0.42 | -0.05 | -0.56% | 0.25% | 2.0% |
| 5 | -0.37 | -0.02 | -0.50% | 0.24% | 1.9% |
| 10 | -0.35 | 0.00 | -0.46% | 0.23% | 1.9% |
| 20 | -0.34 | 0.00 | -0.46% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.33 | 0.33 | 0.34 | 0.35 | 0.35 | 0.34 | 0.35 | 0.33 | 0.34 | 0.34 | 0.37 | 0.38 | 0.38 | 0.38 | 0.38 | 0.36 | 0.34 | 0.32 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | -0.35 | -0.59 |
| 2013 | 0.71 | -0.91 | -1.25 |
| 2014 | 0.82 | 1.55 | 1.14 |
| 2015 | 0.38 | -1.05 | -1.44 |
| 2016 | -0.26 | -0.28 | -0.68 |
| 2017 | 0.38 | 1.43 | 1.04 |
| 2018 | 0.04 | 0.39 | 0.06 |
| 2019 | 0.16 | -0.28 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.31 | 0.25 |
