# dx_short_exdiv_cover__k3_z

Declared dividends: yield x rank of persistent short volume (S1), long the 3 sessions before the ex-date, short the 3 after (used from the session after the declaration) [k=3, z].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0056 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.49 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-2.54** |
| Sharpe, net, traded one session later | -2.43 |
| Sharpe, net of the cost model ($100M) | -3.92 |
| annual return, net of 5 bps | -3.89% |
| daily turnover | 29.1% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year | 0.14% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | -0.01 | 0.01 | 0.02 | 0.03 | 0.11 | 0.00 | 0.10 | 0.03 | -0.12 | -0.05 | -0.05 | -0.07 | 0.01 | 0.03 | -2.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.88 | -0.18 | -10.80% | 10.15% | 80.6% |
| 2 | -4.28 | -0.28 | -7.60% | 6.86% | 54.4% |
| 5 | -3.55 | -0.15 | -5.72% | 5.24% | 41.6% |
| 10 | -2.96 | 0.01 | -4.60% | 4.37% | 34.7% |
| 20 | -2.54 | 0.02 | -3.89% | 3.67% | 29.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.06 | -0.15 | -0.04 | 0.26 | 0.26 | 0.08 | -0.01 | -0.02 | 0.39 | 0.37 | 0.21 | 0.32 | 0.05 | 0.04 | 0.08 | 0.06 | 0.36 | 0.28 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.06 | 0.12 | -1.10 |
| 2013 | -0.04 | 1.07 | -1.23 |
| 2014 | -0.39 | -1.58 | -4.67 |
| 2015 | 0.11 | -1.70 | -4.20 |
| 2016 | -0.62 | -1.11 | -3.63 |
| 2017 | -0.22 | 0.95 | -2.17 |
| 2018 | 0.15 | -0.04 | -3.06 |
| 2019 | 0.30 | 2.32 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.05 | 0.09 |
