# rev_5d

Minus the 5-session return.

Family A, catalogue idea A9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 17.8% |
| cost-model cost a year | 3.28% |
| long leg / short leg excess return a year | 1.17% / 1.13% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.35 | 0.10 | -0.06 | -0.04 | -0.40 | -0.54 | -0.18 | -0.14 | 0.14 | 0.48 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.41 | 0.71 | -6.13% | 7.69% | 61.0% |
| 2 | -0.86 | 0.83 | -2.27% | 4.22% | 33.5% |
| 5 | -0.27 | 0.91 | -0.75% | 3.00% | 23.8% |
| 10 | -0.07 | 0.77 | -0.20% | 2.25% | 17.8% |
| 20 | -0.12 | 0.46 | -0.39% | 1.67% | 13.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.13 | 0.16 | 0.22 | 0.25 | 0.20 | 0.11 | 0.16 | 0.08 | 0.06 | -0.02 | -0.13 | -0.10 | -0.13 | -0.17 | 0.03 | 0.17 | 0.07 | -0.09 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 2.48 | 1.51 |
| 2013 | 0.86 | 1.53 | 0.47 |
| 2014 | 0.58 | -0.76 | -1.52 |
| 2015 | 0.86 | -0.83 | -1.51 |
| 2016 | 0.21 | 1.98 | 1.19 |
| 2017 | 0.80 | 1.35 | 0.33 |
| 2018 | 0.61 | -0.05 | -0.92 |
| 2019 | -0.15 | 1.34 | 0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.39 | 0.94 |
