# rev_1d.barra

Minus today's return (baseline daily reversal).

Family A, catalogue idea A; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0101 |
| IC information ratio, annualised | 2.58 |
| IC t-stat (Newey-West, 10 lags) | 5.59 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.52 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **-2.08** |
| Sharpe, net, traded one session later | -2.71 |
| Sharpe, net of the cost model ($100M) | -4.01 |
| annual return, net of 5 bps | -4.27% |
| daily turnover | 39.3% |
| cost-model cost a year | 9.06% |
| long leg / short leg excess return a year | 0.22% / 0.71% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | -0.07 | -0.00 | 0.03 | 0.09 | 0.08 | 0.02 | 0.02 | -0.01 | 0.03 | -2.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.35 | 1.52 | -14.97% | 17.81% | 141.3% |
| 2 | -4.12 | 1.39 | -8.81% | 11.53% | 91.5% |
| 5 | -3.10 | 1.14 | -6.65% | 8.85% | 70.2% |
| 10 | -2.51 | 0.85 | -5.22% | 6.74% | 53.5% |
| 20 | -2.08 | 0.45 | -4.27% | 4.96% | 39.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.01 | 0.17 | -0.04 | 0.05 | -0.24 | -0.10 | 0.09 | 0.15 | 0.05 | -0.13 | 0.01 | 0.25 | 0.05 | 0.04 | -0.19 | -0.23 | -0.02 | 0.16 | -0.03 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 0.24 | -2.89 |
| 2013 | 0.54 | 1.64 | -1.82 |
| 2014 | 1.47 | 1.75 | -0.97 |
| 2015 | 1.65 | 0.53 | -1.21 |
| 2016 | 1.35 | -0.70 | -2.97 |
| 2017 | 0.64 | 0.31 | -2.23 |
| 2018 | 0.68 | -1.46 | -4.14 |
| 2019 | 1.44 | 1.82 | -1.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 1.21 | 1.38 |
