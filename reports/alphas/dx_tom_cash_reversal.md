# dx_tom_cash_reversal

Turn-of-month cash cycle: short the mutual-fund-adviser 13F ownership share over the 4 sessions before the month's first session, long it over the 4 from it (one session later after the move to T+2 settlement, 2017-09-05); zero otherwise [k=4, rank].

Family D, catalogue idea F7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 62% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -2.53 |
| annual return, net of 5 bps | -2.22% |
| daily turnover | 25.1% |
| cost-model cost a year | 9.22% |
| long leg / short leg excess return a year | 0.68% / 0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.06 | 0.05 | 0.08 | -0.09 | -0.06 | 0.05 | -0.00 | 0.09 | 0.00 | 0.03 | 0.06 | -0.01 | 0.03 | 0.04 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.64 | -0.07 | -2.64% | 2.48% | 19.7% |
| 2 | -1.74 | 0.16 | -2.67% | 2.65% | 21.1% |
| 5 | -1.46 | 0.34 | -2.45% | 2.75% | 21.8% |
| 10 | -1.00 | 0.43 | -2.34% | 3.09% | 24.5% |
| 20 | -0.72 | 0.39 | -2.22% | 3.16% | 25.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | -0.01 | -0.00 | 0.11 | -0.04 | -0.02 | -0.05 | -0.03 | 0.06 | 0.15 | 0.07 | 0.01 | -0.12 | -0.29 | -0.23 | -0.25 | -0.15 | 0.14 | 0.09 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 0.59 | -0.80 |
| 2013 | 0.50 | -1.41 | -2.84 |
| 2014 | 0.78 | 1.55 | 0.51 |
| 2015 | -0.50 | 0.52 | -0.53 |
| 2016 | 0.68 | 0.38 | -0.94 |
| 2017 | -0.20 | 0.67 | -0.29 |
| 2018 | 0.38 | 0.01 | -0.85 |
| 2019 | -0.68 | 0.41 | -0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | -0.06 | 0.23 |
