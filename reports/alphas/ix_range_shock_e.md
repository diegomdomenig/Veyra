# ix_range_shock_e

Minus log of today's 09:30-15:30 high/low range over its previous 63-session mean.

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 5.74 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.66 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-1.21** |
| Sharpe, net, traded one session later | -1.46 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -2.85% |
| daily turnover | 19.5% |
| cost-model cost a year | 3.36% |
| long leg / short leg excess return a year | -0.38% / 0.35% |
| beta to the equal-weighted market | -0.08 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.49 | -0.49 | -0.07 | 0.09 | 0.07 | 0.04 | 0.28 | 0.21 | 0.16 | -0.13 | -0.09 | -0.18 | -0.18 | -0.15 | 0.10 | 0.41 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.81 | 1.66 | -12.90% | 15.39% | 122.2% |
| 2 | -3.72 | 0.48 | -7.02% | 7.68% | 61.0% |
| 5 | -2.37 | 0.11 | -4.83% | 4.80% | 38.1% |
| 10 | -1.66 | -0.01 | -3.62% | 3.35% | 26.6% |
| 20 | -1.21 | -0.06 | -2.85% | 2.45% | 19.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.00 | 0.05 | -0.08 | 0.07 | -0.11 | 0.05 | -0.09 | -0.06 | 0.10 | 0.15 | 0.04 | 0.18 | 0.05 | -0.02 | 0.00 | 0.10 | 0.09 | -0.04 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.34 | -0.40 | -1.83 |
| 2013 | 0.94 | 0.67 | -0.92 |
| 2014 | 1.42 | 1.77 | 0.99 |
| 2015 | 1.13 | 0.80 | -0.25 |
| 2016 | 0.28 | -1.44 | -2.41 |
| 2017 | 0.49 | -0.46 | -1.97 |
| 2018 | 0.33 | 0.27 | -1.30 |
| 2019 | -0.67 | -2.25 | -3.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.84 | 0.72 |
