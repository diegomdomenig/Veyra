# dx_emp_growth_text__h63_rank

Hiring: minus the log change in the employee count stated in 10-K Item 1 (regex) against the previous fiscal year's 10-K, held h sessions [h=63, rank].

Family D, catalogue idea TX13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.43 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | -0.10% / -0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 17% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | -0.15 | 0.04 | -0.05 | -0.14 | -0.31 | 0.00 | -0.39 | 0.04 | 0.21 | 0.32 | 0.27 | 0.38 | -0.24 | 0.38 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.44 | -4.26% | 1.74% | 13.8% |
| 2 | -0.55 | -0.23 | -0.97% | 0.31% | 2.5% |
| 5 | -0.57 | -0.27 | -1.02% | 0.29% | 2.3% |
| 10 | -0.56 | -0.27 | -1.02% | 0.28% | 2.2% |
| 20 | -0.55 | -0.27 | -1.01% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.24 | -0.28 | -0.11 | -0.11 | -0.14 | -0.21 | -0.19 | -0.17 | -0.09 | -0.22 | -0.20 | -0.34 | -0.50 | -0.63 | -0.44 | -0.44 | -0.43 | -0.48 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.87 | 1.51 | 1.19 |
| 2013 | -0.84 | 0.14 | -0.28 |
| 2014 | -0.38 | -0.81 | -1.20 |
| 2015 | -1.13 | -0.31 | -0.65 |
| 2016 | 0.45 | 0.98 | 0.71 |
| 2017 | -0.04 | -2.08 | -2.39 |
| 2018 | -0.02 | -1.50 | -1.78 |
| 2019 | -0.04 | -0.10 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.42 | -0.14 |
