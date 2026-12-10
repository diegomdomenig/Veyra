# seasonality.plain

Mean return of the coming 21 sessions in years 2-10 ago (same calendar window).

Family C, catalogue idea C9; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.90 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 10.1% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year | 0.54% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.02 | 0.01 | -0.04 | 0.02 | 0.05 | 0.15 | 0.01 | -0.11 | 0.04 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 0.98 | -2.35% | 3.80% | 30.2% |
| 2 | -0.31 | 0.81 | -0.55% | 1.75% | 13.9% |
| 5 | -0.15 | 0.67 | -0.28% | 1.27% | 10.1% |
| 10 | -0.22 | 0.44 | -0.42% | 1.02% | 8.1% |
| 20 | -0.41 | 0.13 | -0.81% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.35 | 0.30 | 0.21 | 0.16 | 0.13 | 0.14 | 0.10 | 0.13 | 0.13 | 0.09 | 0.04 | -0.01 | -0.06 | -0.05 | -0.11 | -0.18 | -0.28 | -0.31 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 0.47 | -0.29 |
| 2013 | 0.59 | 0.07 | -1.00 |
| 2014 | 0.72 | 2.03 | 1.16 |
| 2015 | 0.57 | 1.67 | 0.86 |
| 2016 | 0.39 | -0.32 | -0.96 |
| 2017 | 0.86 | 0.66 | -0.31 |
| 2018 | -0.00 | -0.63 | -1.46 |
| 2019 | 0.39 | 1.64 | 0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.50 | 0.23 |
