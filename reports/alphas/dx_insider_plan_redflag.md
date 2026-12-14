# dx_insider_plan_redflag

Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 footnote) whose first observed sale came within 30 days of adoption or amendment (short cooling-off), from the known session of the first Form 4 citing the plan, summed over the last h sessions [h=120, rank].

Family D, catalogue idea IN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.08 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.13% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.02 | 0.02 | 0.03 | 0.06 | -0.18 | -0.00 | -0.08 | -0.08 | 0.09 | 0.06 | 0.04 | 0.01 | -0.06 | 0.06 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.02 | -0.72% | 0.53% | 4.2% |
| 2 | -0.30 | -0.02 | -0.71% | 0.41% | 3.2% |
| 5 | -0.31 | -0.04 | -0.71% | 0.37% | 2.9% |
| 10 | -0.33 | -0.07 | -0.75% | 0.34% | 2.7% |
| 20 | -0.37 | -0.12 | -0.81% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.19 | 0.20 | 0.22 | 0.24 | 0.25 | 0.26 | 0.28 | 0.30 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 | 0.29 | 0.31 | 0.31 | 0.34 | 0.37 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | 1.10 | 0.76 |
| 2013 | 0.70 | -0.93 | -1.23 |
| 2014 | -0.43 | -0.61 | -0.94 |
| 2015 | 1.22 | 1.03 | 0.73 |
| 2016 | -0.78 | -0.06 | -0.37 |
| 2017 | 0.33 | 0.35 | 0.09 |
| 2018 | -0.31 | -0.19 | -0.45 |
| 2019 | 0.49 | -0.58 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.05 | 0.43 |
