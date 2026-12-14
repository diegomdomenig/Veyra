# dx_insider_plan_redflag__h120_z

Minus the number of 10b5-1 plans (insider x adoption date parsed from the Form 4 footnote) whose first observed sale came within 30 days of adoption or amendment (short cooling-off), from the known session of the first Form 4 citing the plan, summed over the last h sessions [h=120, z].

Family D, catalogue idea IN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | 0.10% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.03 | 0.02 | 0.03 | 0.06 | -0.18 | -0.00 | -0.09 | -0.09 | 0.08 | 0.07 | 0.04 | 0.02 | -0.06 | 0.06 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.05 | -0.67% | 0.54% | 4.3% |
| 2 | -0.28 | -0.01 | -0.67% | 0.41% | 3.3% |
| 5 | -0.29 | -0.03 | -0.68% | 0.37% | 2.9% |
| 10 | -0.31 | -0.06 | -0.72% | 0.34% | 2.7% |
| 20 | -0.35 | -0.11 | -0.79% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.18 | 0.19 | 0.19 | 0.21 | 0.23 | 0.23 | 0.24 | 0.27 | 0.29 | 0.29 | 0.29 | 0.30 | 0.29 | 0.31 | 0.29 | 0.30 | 0.29 | 0.32 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 1.19 | 0.78 |
| 2013 | 0.71 | -0.74 | -1.09 |
| 2014 | -0.42 | -0.52 | -0.88 |
| 2015 | 1.19 | 0.89 | 0.55 |
| 2016 | -0.79 | 0.07 | -0.29 |
| 2017 | 0.29 | 0.60 | 0.27 |
| 2018 | -0.33 | -0.30 | -0.60 |
| 2019 | 0.49 | -0.47 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.05 | 0.41 |
