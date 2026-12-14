# dx_insider_plan_redflag__h240_z

Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 footnote) whose first observed sale came within 30 days of adoption or amendment (short cooling-off), from the known session of the first Form 4 citing the plan, summed over the last h sessions [h=240, z].

Family D, catalogue idea IN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.32% / -0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.02 | 0.01 | 0.04 | 0.07 | -0.18 | -0.00 | -0.13 | -0.05 | 0.11 | 0.06 | 0.02 | 0.02 | -0.07 | 0.07 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.29 | -1.16% | 0.36% | 2.8% |
| 2 | -0.60 | -0.32 | -1.15% | 0.30% | 2.4% |
| 5 | -0.60 | -0.32 | -1.14% | 0.28% | 2.2% |
| 10 | -0.60 | -0.33 | -1.14% | 0.27% | 2.1% |
| 20 | -0.59 | -0.32 | -1.11% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.22 | 0.25 | 0.27 | 0.29 | 0.29 | 0.29 | 0.31 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 0.77 | 0.48 |
| 2013 | 1.04 | -1.44 | -1.75 |
| 2014 | -0.62 | -1.90 | -2.19 |
| 2015 | 0.95 | 0.02 | -0.27 |
| 2016 | -0.71 | 0.49 | 0.22 |
| 2017 | 0.88 | 0.69 | 0.45 |
| 2018 | -0.13 | -0.89 | -1.15 |
| 2019 | 0.37 | -0.57 | -0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.11 | 0.36 |
