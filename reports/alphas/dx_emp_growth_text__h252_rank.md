# dx_emp_growth_text__h252_rank

Hiring: minus the log change in the employee count stated in 10-K Item 1 (regex) against the previous fiscal year's 10-K, held h sessions [h=252, rank].

Family D, catalogue idea TX13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.27 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | -0.19% / -0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 68% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.17 | 0.06 | -0.05 | -0.16 | -0.35 | 0.00 | -0.41 | 0.07 | 0.25 | 0.34 | 0.28 | 0.42 | -0.28 | 0.45 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.21 | -1.03% | 0.37% | 2.9% |
| 2 | -0.53 | -0.24 | -0.99% | 0.29% | 2.3% |
| 5 | -0.53 | -0.25 | -0.99% | 0.28% | 2.2% |
| 10 | -0.53 | -0.25 | -0.98% | 0.27% | 2.1% |
| 20 | -0.51 | -0.24 | -0.96% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.28 | -0.27 | -0.29 | -0.29 | -0.29 | -0.30 | -0.29 | -0.29 | -0.29 | -0.28 | -0.27 | -0.28 | -0.28 | -0.30 | -0.29 | -0.29 | -0.29 | -0.30 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 1.80 | 1.52 |
| 2013 | 0.01 | 0.03 | -0.36 |
| 2014 | -0.48 | -0.77 | -1.10 |
| 2015 | -0.34 | -0.36 | -0.65 |
| 2016 | 0.48 | 1.10 | 0.87 |
| 2017 | -1.16 | -2.14 | -2.41 |
| 2018 | -0.67 | -1.62 | -1.87 |
| 2019 | -0.55 | -0.35 | -0.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.33 | -0.18 |
