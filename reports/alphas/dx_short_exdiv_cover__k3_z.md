# dx_short_exdiv_cover__k3_z

Declared dividends: yield x rank of persistent short volume (S1), long the 3 sessions before the ex-date, short the 3 after (used from the session after the declaration) [k=3, z].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-2.70** |
| Sharpe, net, traded one session later | -2.49 |
| Sharpe, net of the cost model ($100M) | -3.90 |
| annual return, net of 5 bps | -3.87% |
| daily turnover | 27.4% |
| cost-model cost a year | 5.20% |
| long leg / short leg excess return a year | 0.08% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.00 | -0.01 | 0.03 | 0.06 | 0.14 | 0.00 | 0.11 | 0.02 | -0.15 | -0.07 | -0.05 | -0.08 | 0.02 | 0.04 | -2.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.87 | -0.67 | -12.08% | 10.47% | 83.1% |
| 2 | -4.66 | -0.55 | -7.91% | 6.72% | 53.3% |
| 5 | -3.84 | -0.33 | -5.86% | 5.11% | 40.5% |
| 10 | -3.23 | -0.17 | -4.71% | 4.22% | 33.5% |
| 20 | -2.70 | -0.11 | -3.87% | 3.45% | 27.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.04 | -0.11 | -0.01 | 0.15 | 0.16 | 0.09 | -0.07 | 0.15 | 0.40 | 0.29 | 0.29 | 0.28 | 0.02 | -0.03 | 0.06 | 0.10 | 0.39 | 0.43 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.94 | 0.15 | -1.07 |
| 2013 | 0.20 | 1.28 | -1.01 |
| 2014 | -0.65 | -1.73 | -4.79 |
| 2015 | 0.34 | -1.74 | -4.25 |
| 2016 | -0.90 | -1.66 | -4.12 |
| 2017 | -0.04 | 0.89 | -2.29 |
| 2018 | 0.46 | 0.53 | -2.60 |
| 2019 | 0.08 | 1.38 | -1.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.04 | 0.16 |
