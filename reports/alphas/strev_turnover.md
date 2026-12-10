# strev_turnover

1-month return, reversed for low and continued for high abnormal turnover.

Family A, catalogue idea A3,C14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year | 0.06% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.18 | -0.07 | -0.00 | -0.01 | 0.15 | 0.05 | -0.06 | -0.01 | -0.07 | -0.00 | -0.17 | -0.02 | 0.06 | 0.10 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 0.78 | -2.96% | 3.78% | 30.0% |
| 2 | -0.85 | 0.71 | -1.22% | 1.98% | 15.7% |
| 5 | -0.68 | 0.48 | -1.01% | 1.46% | 11.6% |
| 10 | -0.61 | 0.29 | -0.95% | 1.16% | 9.2% |
| 20 | -0.45 | 0.24 | -0.75% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.09 | 0.08 | 0.12 | 0.09 | 0.05 | 0.04 | 0.09 | 0.05 | 0.02 | 0.01 | 0.00 | -0.06 | -0.07 | -0.12 | -0.15 | -0.17 | -0.13 | -0.15 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | -0.54 | -1.32 |
| 2013 | 0.01 | -0.71 | -1.45 |
| 2014 | 0.07 | 0.45 | -0.19 |
| 2015 | 0.06 | 0.36 | -0.28 |
| 2016 | 0.22 | 1.21 | 0.56 |
| 2017 | 0.18 | 0.70 | -0.02 |
| 2018 | 0.09 | 0.80 | 0.07 |
| 2019 | 0.18 | -0.54 | -1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.09 | -0.28 |
