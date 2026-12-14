# dx_short_exdiv_cover__k10_z

Declared dividends: yield x rank of persistent short volume (S1), long the 10 sessions before the ex-date, short the 10 after (used from the session after the declaration) [k=10, z].

Family D, catalogue idea S14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.30 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.86 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **-0.98** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 13.5% |
| cost-model cost a year | 2.00% |
| long leg / short leg excess return a year | 0.11% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.08 | 0.02 | 0.04 | 0.05 | 0.28 | -0.04 | 0.23 | 0.01 | -0.31 | -0.14 | -0.12 | -0.16 | 0.08 | 0.19 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.62 | -0.86 | -5.44% | 3.90% | 31.0% |
| 2 | -2.92 | -0.62 | -4.18% | 3.05% | 24.2% |
| 5 | -2.18 | -0.07 | -2.95% | 2.60% | 20.7% |
| 10 | -1.54 | 0.28 | -2.02% | 2.14% | 17.0% |
| 20 | -0.98 | 0.49 | -1.31% | 1.71% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.20 | -0.17 | -0.04 | 0.21 | 0.37 | 0.32 | 0.29 | 0.40 | 0.54 | 0.61 | 0.56 | 0.41 | 0.44 | 0.33 | 0.25 | 0.29 | 0.26 | 0.23 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 0.53 | -0.37 |
| 2013 | -0.06 | 0.47 | -0.95 |
| 2014 | -0.17 | -0.77 | -2.60 |
| 2015 | -0.68 | -0.09 | -1.53 |
| 2016 | -0.56 | -1.99 | -3.41 |
| 2017 | -0.91 | 2.02 | 0.39 |
| 2018 | -0.35 | 0.72 | -0.92 |
| 2019 | -0.23 | 2.99 | 1.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.42 | -0.17 |
