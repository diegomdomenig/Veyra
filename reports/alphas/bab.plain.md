# bab.plain

Minus the 252-session market beta.

Family H, catalogue idea H1,G2; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 1.7% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | -0.03% / 0.09% |
| beta to the equal-weighted market | -0.32 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.81 | -0.96 | -0.35 | 0.16 | -0.06 | 0.14 | 0.25 | 0.03 | 0.23 | 0.02 | 0.94 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | -0.00 | -0.65% | 0.40% | 3.2% |
| 2 | -0.09 | -0.00 | -0.55% | 0.27% | 2.2% |
| 5 | -0.08 | -0.00 | -0.51% | 0.24% | 1.9% |
| 10 | -0.08 | 0.00 | -0.48% | 0.23% | 1.8% |
| 20 | -0.07 | 0.01 | -0.43% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.49 | 0.49 | 0.49 | 0.50 | 0.51 | 0.51 | 0.50 | 0.50 | 0.52 | 0.53 | 0.52 | 0.53 | 0.54 | 0.55 | 0.54 | 0.55 | 0.54 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | -0.56 | -0.64 |
| 2013 | 0.22 | -0.77 | -0.88 |
| 2014 | 1.22 | 0.72 | 0.64 |
| 2015 | 2.10 | 1.28 | 1.20 |
| 2016 | -0.22 | -0.36 | -0.42 |
| 2017 | -0.07 | -0.43 | -0.53 |
| 2018 | 0.59 | 0.59 | 0.51 |
| 2019 | -0.66 | -0.48 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.41 | 0.33 |
