# dx_reserve_release__q8_z

Reserve builds: change over q quarters of allowance for doubtful accounts / gross receivables plus warranty accrual / TTM revenue (whichever the firm reports); positive for builds, negative for releases [q=8, z].

Family D, catalogue idea FN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -2.73 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, best half-life | -0.28 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | -0.87% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.07 | -0.05 | 0.05 | 0.01 | -0.10 | -0.03 | -0.11 | -0.02 | 0.04 | 0.03 | -0.05 | 0.04 | -0.04 | 0.04 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.35 | -1.49% | 0.43% | 3.4% |
| 2 | -0.58 | -0.30 | -1.26% | 0.35% | 2.7% |
| 5 | -0.55 | -0.29 | -1.21% | 0.32% | 2.6% |
| 10 | -0.54 | -0.28 | -1.19% | 0.31% | 2.5% |
| 20 | -0.56 | -0.31 | -1.22% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.25 | -0.28 | -0.27 | -0.28 | -0.29 | -0.28 | -0.28 | -0.27 | -0.28 | -0.25 | -0.25 | -0.22 | -0.22 | -0.21 | -0.20 | -0.18 | -0.19 | -0.18 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | 0.91 | 0.60 |
| 2013 | -0.24 | 0.46 | 0.18 |
| 2014 | 0.08 | -0.80 | -1.03 |
| 2015 | -0.43 | 0.68 | 0.38 |
| 2016 | -0.48 | -0.71 | -0.96 |
| 2017 | -0.87 | -1.21 | -1.45 |
| 2018 | -0.53 | -0.94 | -1.17 |
| 2019 | 0.36 | -0.19 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.32 | -0.39 |
