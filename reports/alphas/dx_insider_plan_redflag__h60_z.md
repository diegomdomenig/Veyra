# dx_insider_plan_redflag__h60_z

Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 footnote) whose first observed sale came within 30 days of adoption or amendment (short cooling-off), from the known session of the first Form 4 citing the plan, summed over the last h sessions [h=60, z].

Family D, catalogue idea IN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | 0.01% / 1.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | 0.01 | -0.01 | 0.03 | 0.07 | -0.17 | -0.00 | -0.08 | -0.07 | 0.09 | 0.08 | 0.03 | -0.00 | -0.05 | 0.06 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.44 | 0.15% | 0.93% | 7.4% |
| 2 | 0.11 | 0.39 | 0.32% | 0.63% | 5.0% |
| 5 | 0.13 | 0.39 | 0.38% | 0.53% | 4.2% |
| 10 | 0.07 | 0.32 | 0.21% | 0.46% | 3.6% |
| 20 | -0.07 | 0.17 | -0.18% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.10 | 0.14 | 0.17 | 0.21 | 0.20 | 0.15 | 0.22 | 0.27 | 0.21 | 0.18 | 0.22 | 0.22 | 0.18 | 0.20 | 0.17 | 0.23 | 0.23 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 2.07 | 1.74 |
| 2013 | 0.44 | -0.47 | -0.76 |
| 2014 | -0.02 | -0.54 | -0.85 |
| 2015 | 1.20 | 1.24 | 1.00 |
| 2016 | -1.12 | 0.29 | 0.01 |
| 2017 | 0.01 | 1.09 | 0.83 |
| 2018 | -0.48 | 0.02 | -0.21 |
| 2019 | 0.68 | -0.32 | -0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.05 | 0.40 |
