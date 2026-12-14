# dx_dso_shock__h32_z

DSO shock: minus the relative change of days sales outstanding (receivables / quarterly revenue x 91) against the same quarter a year earlier, held h sessions after the filing [h=32, z].

Family D, catalogue idea FN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | -0.37% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 27% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.01 | -0.02 | 0.09 | -0.01 | 0.01 | 0.04 | -0.05 | -0.00 | -0.02 | -0.09 | 0.05 | -0.03 | 0.08 | 0.03 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.55 | -1.18% | 2.91% | 23.1% |
| 2 | -0.19 | 0.17 | -0.44% | 0.57% | 4.5% |
| 5 | -0.25 | 0.06 | -0.59% | 0.47% | 3.7% |
| 10 | -0.27 | 0.02 | -0.62% | 0.42% | 3.3% |
| 20 | -0.22 | 0.05 | -0.51% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.52 | 0.52 | 0.49 | 0.63 | 0.54 | 0.35 | 0.28 | 0.29 | 0.33 | 0.26 | 0.18 | 0.22 | 0.22 | 0.06 | -0.00 | 0.02 | -0.05 | -0.06 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.26 | 0.96 | 0.60 |
| 2013 | 0.65 | 1.45 | 1.05 |
| 2014 | 0.76 | 0.77 | 0.46 |
| 2015 | 0.57 | -1.00 | -1.35 |
| 2016 | 0.94 | 0.98 | 0.62 |
| 2017 | 0.60 | -1.33 | -1.72 |
| 2018 | 0.33 | -0.79 | -1.15 |
| 2019 | 0.30 | 0.24 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.31 | 0.70 |
