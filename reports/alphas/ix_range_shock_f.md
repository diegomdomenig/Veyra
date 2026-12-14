# ix_range_shock_f

Minus log of today's daily high/low range over its previous 63-session mean.

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 5.82 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.77 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-1.23** |
| Sharpe, net, traded one session later | -1.49 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -3.01% |
| daily turnover | 19.4% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year | -0.47% / 0.32% |
| beta to the equal-weighted market | -0.09 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.53 | -0.50 | -0.06 | 0.10 | 0.05 | 0.04 | 0.28 | 0.20 | 0.15 | -0.12 | -0.09 | -0.18 | -0.19 | -0.14 | 0.09 | 0.44 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.65 | 1.77 | -12.68% | 15.36% | 121.9% |
| 2 | -3.59 | 0.55 | -6.86% | 7.66% | 60.8% |
| 5 | -2.33 | 0.10 | -4.82% | 4.78% | 38.0% |
| 10 | -1.66 | -0.05 | -3.71% | 3.34% | 26.5% |
| 20 | -1.23 | -0.13 | -3.01% | 2.44% | 19.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | -0.00 | 0.05 | -0.11 | 0.06 | -0.11 | 0.01 | -0.08 | -0.07 | 0.09 | 0.13 | 0.03 | 0.18 | 0.04 | -0.02 | -0.02 | 0.12 | 0.10 | -0.05 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.32 | -0.27 | -1.59 |
| 2013 | 0.86 | 0.72 | -0.84 |
| 2014 | 1.36 | 1.57 | 0.79 |
| 2015 | 1.16 | 0.67 | -0.31 |
| 2016 | 0.29 | -1.31 | -2.22 |
| 2017 | 0.56 | -0.29 | -1.70 |
| 2018 | 0.34 | -0.42 | -1.92 |
| 2019 | -0.57 | -2.29 | -3.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.89 | 0.73 |
