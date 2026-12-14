# ix_rev_last30_5

Minus the 5-session sum of last-half-hour returns (15:30 -> close).

Family J, catalogue idea J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.30 |
| IC t-stat (Newey-West, 10 lags) | 6.24 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.57 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 10.6% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year | 0.41% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.17 | 0.02 | 0.03 | -0.04 | -0.40 | -0.03 | -0.15 | -0.02 | 0.12 | 0.16 | 0.22 | 0.18 | -0.15 | 0.22 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | 1.57 | -4.64% | 6.95% | 55.2% |
| 2 | -1.33 | 1.08 | -2.20% | 3.73% | 29.6% |
| 5 | -0.79 | 0.87 | -1.35% | 2.58% | 20.5% |
| 10 | -0.59 | 0.61 | -1.04% | 1.88% | 14.9% |
| 20 | -0.48 | 0.38 | -0.88% | 1.34% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.33 | 0.29 | 0.16 | 0.10 | 0.12 | 0.14 | 0.10 | 0.21 | 0.18 | 0.18 | 0.19 | 0.15 | 0.14 | 0.18 | 0.23 | 0.20 | 0.12 | -0.02 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.10 | 2.40 | 1.37 |
| 2013 | 1.05 | 0.32 | -0.75 |
| 2014 | 0.49 | 0.99 | 0.02 |
| 2015 | 0.36 | -0.45 | -1.18 |
| 2016 | 0.51 | 0.39 | -0.47 |
| 2017 | 0.25 | -0.04 | -0.82 |
| 2018 | 0.61 | -0.87 | -1.70 |
| 2019 | 1.04 | 0.87 | 0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.48 | 1.04 |
