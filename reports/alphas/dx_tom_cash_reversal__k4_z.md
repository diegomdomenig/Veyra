# dx_tom_cash_reversal__k4_z

Turn-of-month cash cycle: short the mutual-fund-adviser 13F ownership share over the 4 sessions before the month's first session, long it over the 4 from it (one session later after the move to T+2 settlement, 2017-09-05); zero otherwise [k=4, z].

Family D, catalogue idea F7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 62% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -2.06 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 25.1% |
| cost-model cost a year | 8.81% |
| long leg / short leg excess return a year | 0.87% / 1.38% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.09 | 0.08 | 0.08 | -0.09 | -0.09 | 0.05 | 0.01 | 0.07 | 0.01 | 0.02 | 0.08 | 0.01 | 0.01 | 0.05 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.37 | 0.03 | -2.55% | 2.49% | 19.7% |
| 2 | -1.70 | 0.13 | -2.82% | 2.78% | 22.0% |
| 5 | -1.34 | 0.44 | -2.53% | 3.11% | 24.7% |
| 10 | -0.82 | 0.67 | -1.96% | 3.30% | 26.2% |
| 20 | -0.37 | 0.72 | -1.16% | 3.17% | 25.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.02 | 0.03 | 0.15 | -0.04 | -0.04 | -0.06 | -0.07 | 0.03 | 0.15 | 0.06 | 0.02 | -0.08 | -0.29 | -0.23 | -0.24 | -0.18 | 0.13 | 0.08 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 0.99 | -0.34 |
| 2013 | 0.51 | -1.33 | -2.57 |
| 2014 | 0.79 | 2.30 | 1.32 |
| 2015 | -0.51 | 0.47 | -0.64 |
| 2016 | 0.67 | 0.37 | -0.85 |
| 2017 | -0.12 | 0.29 | -0.66 |
| 2018 | 0.26 | 1.51 | 0.58 |
| 2019 | -0.59 | 0.70 | -0.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | -0.06 | 0.23 |
