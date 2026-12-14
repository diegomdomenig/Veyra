# dx_quiet_range_run__k2_rank

Minus log of the mean 09:30-15:30 range over the last K sessions over its 63-session mean before (runs of compressed range) [K=2, rank].

Family D, catalogue idea M13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-1.07** |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -2.42% |
| daily turnover | 15.3% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year | -0.32% / 0.17% |
| beta to the equal-weighted market | -0.07 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.45 | -0.46 | -0.04 | 0.08 | 0.07 | 0.05 | 0.30 | 0.20 | 0.17 | -0.16 | -0.11 | -0.20 | -0.20 | -0.16 | 0.12 | 0.40 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.40 | 1.01 | -8.95% | 10.38% | 82.4% |
| 2 | -3.18 | 0.06 | -5.71% | 5.57% | 44.2% |
| 5 | -2.11 | -0.12 | -4.10% | 3.61% | 28.7% |
| 10 | -1.49 | -0.13 | -3.10% | 2.58% | 20.5% |
| 20 | -1.07 | -0.11 | -2.42% | 1.92% | 15.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.07 | 0.04 | 0.02 | -0.02 | -0.04 | -0.04 | -0.14 | 0.04 | 0.21 | 0.12 | 0.12 | 0.14 | -0.00 | 0.00 | 0.08 | 0.13 | 0.06 | 0.07 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.03 | -0.59 | -1.79 |
| 2013 | 0.62 | 0.61 | -0.70 |
| 2014 | 1.05 | 1.56 | 0.89 |
| 2015 | 0.80 | 0.52 | -0.35 |
| 2016 | -0.05 | -1.51 | -2.33 |
| 2017 | 0.78 | -0.17 | -1.39 |
| 2018 | 0.35 | 0.21 | -1.09 |
| 2019 | -0.65 | -1.90 | -2.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.53 | 0.61 |
