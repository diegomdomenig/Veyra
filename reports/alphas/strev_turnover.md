# strev_turnover

1-month return, reversed for low and continued for high abnormal turnover.

Family A, catalogue idea A3,C14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year | 0.06% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.18 | -0.07 | 0.00 | 0.00 | 0.15 | 0.05 | -0.06 | -0.02 | -0.07 | -0.01 | -0.18 | -0.02 | 0.06 | 0.10 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 0.77 | -2.97% | 3.78% | 30.0% |
| 2 | -0.84 | 0.71 | -1.21% | 1.98% | 15.7% |
| 5 | -0.68 | 0.47 | -1.01% | 1.46% | 11.6% |
| 10 | -0.62 | 0.28 | -0.97% | 1.16% | 9.2% |
| 20 | -0.46 | 0.22 | -0.78% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.09 | 0.08 | 0.12 | 0.09 | 0.05 | 0.04 | 0.09 | 0.05 | 0.02 | 0.01 | 0.00 | -0.06 | -0.07 | -0.11 | -0.15 | -0.17 | -0.13 | -0.16 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | -0.53 | -1.30 |
| 2013 | 0.01 | -0.71 | -1.44 |
| 2014 | 0.07 | 0.44 | -0.19 |
| 2015 | 0.07 | 0.37 | -0.27 |
| 2016 | 0.22 | 1.12 | 0.47 |
| 2017 | 0.17 | 0.71 | -0.00 |
| 2018 | 0.09 | 0.80 | 0.07 |
| 2019 | 0.19 | -0.58 | -1.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.09 | -0.28 |
