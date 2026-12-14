# dx_insider_plan_redflag__h240_z

Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 footnote) whose first observed sale came within 30 days of adoption or amendment (short cooling-off), from the known session of the first Form 4 citing the plan, summed over the last h sessions [h=240, z].

Family D, catalogue idea IN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.25% / -0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.02 | 0.01 | 0.04 | 0.07 | -0.19 | -0.00 | -0.12 | -0.05 | 0.12 | 0.07 | 0.01 | 0.02 | -0.07 | 0.07 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.27 | -1.15% | 0.36% | 2.9% |
| 2 | -0.57 | -0.30 | -1.14% | 0.30% | 2.4% |
| 5 | -0.57 | -0.30 | -1.13% | 0.28% | 2.2% |
| 10 | -0.58 | -0.32 | -1.14% | 0.27% | 2.1% |
| 20 | -0.58 | -0.32 | -1.13% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.18 | 0.17 | 0.19 | 0.18 | 0.18 | 0.18 | 0.21 | 0.22 | 0.24 | 0.25 | 0.25 | 0.26 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | 0.47 | 0.17 |
| 2013 | 1.02 | -1.61 | -1.93 |
| 2014 | -0.66 | -1.57 | -1.85 |
| 2015 | 0.98 | 0.02 | -0.27 |
| 2016 | -0.71 | 0.43 | 0.13 |
| 2017 | 0.85 | 1.11 | 0.86 |
| 2018 | -0.23 | -0.94 | -1.21 |
| 2019 | 0.27 | -0.52 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.10 | 0.34 |
