# tug_12m.plain

12-1 month overnight minus intraday return (overnight/intraday tug of war).

Family C, catalogue idea C16,G12; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -2.90 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.62 |
| Sharpe, gross, best half-life | -0.48 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | -0.42% / -0.78% |
| beta to the equal-weighted market | 0.09 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.49 | 0.65 | 0.36 | -0.05 | 0.04 | -0.42 | -0.21 | -0.15 | -0.27 | 0.13 | 0.62 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.62 | -2.75% | 0.92% | 7.3% |
| 2 | -0.85 | -0.57 | -2.19% | 0.47% | 3.8% |
| 5 | -0.78 | -0.54 | -2.00% | 0.36% | 2.9% |
| 10 | -0.73 | -0.52 | -1.89% | 0.31% | 2.5% |
| 20 | -0.68 | -0.48 | -1.76% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.48 | -0.46 | -0.47 | -0.48 | -0.48 | -0.49 | -0.50 | -0.49 | -0.48 | -0.48 | -0.49 | -0.50 | -0.50 | -0.51 | -0.52 | -0.51 | -0.53 | -0.51 | -0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.05 | -0.35 | -0.51 |
| 2013 | -0.67 | -1.25 | -1.50 |
| 2014 | -0.17 | -0.20 | -0.43 |
| 2015 | -0.62 | -1.39 | -1.60 |
| 2016 | 0.02 | -0.30 | -0.47 |
| 2017 | 0.10 | -0.32 | -0.60 |
| 2018 | -0.88 | 0.03 | -0.20 |
| 2019 | -0.76 | -0.24 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.64 | -0.62 | -0.28 |
