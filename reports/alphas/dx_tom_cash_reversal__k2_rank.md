# dx_tom_cash_reversal__k2_rank

Turn-of-month cash cycle: short the mutual-fund-adviser 13F ownership share over the 2 sessions before the month's first session, long it over the 2 from it (one session later after the move to T+2 settlement, 2017-09-05); zero otherwise [k=2, rank].

Family D, catalogue idea F7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -2.09 |
| annual return, net of 5 bps | -2.12% |
| daily turnover | 23.5% |
| cost-model cost a year | 8.99% |
| long leg / short leg excess return a year | 0.84% / 0.21% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | -0.07 | 0.07 | 0.07 | -0.09 | -0.06 | 0.06 | 0.02 | 0.08 | 0.00 | 0.00 | 0.06 | -0.02 | 0.03 | 0.04 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.41 | -0.14 | -2.58% | 2.44% | 19.4% |
| 2 | -1.77 | 0.08 | -2.77% | 2.64% | 21.0% |
| 5 | -1.44 | 0.22 | -2.57% | 2.70% | 21.4% |
| 10 | -0.96 | 0.29 | -2.40% | 2.85% | 22.7% |
| 20 | -0.59 | 0.30 | -2.12% | 2.96% | 23.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.25 | -0.05 | 0.33 | 0.06 | -0.15 | -0.16 | -0.07 | 0.08 | 0.20 | 0.09 | -0.04 | -0.16 | -0.08 | -0.04 | -0.36 | -0.22 | 0.31 | 0.16 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 0.44 | -0.74 |
| 2013 | 0.26 | -1.88 | -2.93 |
| 2014 | 0.63 | 1.61 | 0.70 |
| 2015 | -0.35 | 0.60 | -0.32 |
| 2016 | 1.05 | 0.28 | -0.87 |
| 2017 | -0.67 | 0.15 | -0.57 |
| 2018 | 0.29 | 0.88 | 0.18 |
| 2019 | -1.01 | -0.15 | -0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.16 | 0.10 |
