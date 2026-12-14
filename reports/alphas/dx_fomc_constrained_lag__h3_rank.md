# dx_fomc_constrained_lag__h3_rank

After an FOMC statement: minus the statement-day 2-year yield change (standardised on pre-2012 statements, known the next session) x financial-constraint rank (small, levered, no dividend, low cash flow), held 3 sessions [h=3, rank].

Family D, catalogue idea R3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -2.78% |
| daily turnover | 8.4% |
| cost-model cost a year | 4.02% |
| long leg / short leg excess return a year | -1.75% / 0.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.03 | -0.03 | 0.00 | 0.03 | 0.04 | -0.02 | 0.04 | -0.00 | -0.06 | -0.01 | -0.04 | -0.01 | -0.01 | 0.01 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.55 | 0.01 | -0.77% | 0.75% | 6.0% |
| 2 | -0.55 | -0.29 | -2.78% | 1.06% | 8.4% |
| 5 | -0.73 | -0.37 | -2.07% | 0.76% | 6.0% |
| 10 | -0.62 | -0.03 | -1.00% | 0.71% | 5.6% |
| 20 | -0.62 | 0.00 | -1.04% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.43 | -0.28 | -0.19 | 0.08 | 0.46 | 0.37 | 0.22 | -0.41 | -0.41 | -0.01 | 0.24 | -0.05 | -0.17 | -0.07 | 0.26 | 0.46 | 0.29 | 0.19 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.76 | 0.65 | 0.43 |
| 2013 | 0.36 | 0.01 | -0.57 |
| 2014 | 0.57 | 0.24 | -0.01 |
| 2015 | 0.01 | -1.40 | -1.70 |
| 2016 | -1.07 | -1.16 | -1.34 |
| 2017 | -0.51 | 0.70 | 0.24 |
| 2018 | 0.33 | -0.83 | -1.03 |
| 2019 | -1.18 | 0.38 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.37 | -0.02 |
