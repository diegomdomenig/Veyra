# dx_tom_cash_reversal__k8_z

Turn-of-month cash cycle: short the mutual-fund-adviser 13F ownership share over the 8 sessions before the month's first session, long it over the 8 from it (one session later after the move to T+2 settlement, 2017-09-05); zero otherwise [k=8, z].

Family D, catalogue idea F7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **-0.60** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -2.15 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 26.2% |
| cost-model cost a year | 7.80% |
| long leg / short leg excess return a year | 0.91% / 0.93% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 76% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | -0.06 | 0.06 | 0.06 | -0.07 | -0.09 | 0.04 | -0.02 | 0.09 | 0.01 | 0.02 | 0.06 | 0.00 | 0.02 | 0.03 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.25 | -2.42% | 2.58% | 20.5% |
| 2 | -1.36 | 0.51 | -2.33% | 2.94% | 23.3% |
| 5 | -0.93 | 0.70 | -2.15% | 3.51% | 27.8% |
| 10 | -0.76 | 0.80 | -1.69% | 3.21% | 25.5% |
| 20 | -0.60 | 0.66 | -1.70% | 3.31% | 26.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.04 | 0.07 | 0.14 | 0.06 | 0.04 | -0.01 | 0.03 | 0.01 | 0.01 | -0.07 | -0.12 | -0.16 | -0.15 | -0.17 | -0.18 | -0.13 | 0.02 | 0.06 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | 0.69 | -0.93 |
| 2013 | 0.06 | -1.16 | -2.69 |
| 2014 | 0.64 | 2.10 | 0.97 |
| 2015 | 0.18 | 0.69 | -0.53 |
| 2016 | 0.31 | 0.33 | -1.13 |
| 2017 | -0.06 | 0.84 | -0.16 |
| 2018 | 0.10 | 0.66 | -0.43 |
| 2019 | -0.27 | 0.65 | -0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.12 | 0.06 |
