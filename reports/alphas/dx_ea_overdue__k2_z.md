# dx_ea_overdue__k2_z

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=2, z].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 7.0% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year | 0.43% / 0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.02 | 0.07 | -0.01 | -0.08 | 0.04 | 0.02 | 0.01 | 0.08 | 0.01 | -0.02 | 0.03 | -0.05 | -0.03 | 0.03 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.89 | -0.74% | 4.43% | 35.2% |
| 2 | 0.03 | 0.65 | 0.10% | 1.99% | 15.8% |
| 5 | 0.07 | 0.60 | 0.22% | 1.27% | 10.1% |
| 10 | 0.09 | 0.55 | 0.21% | 0.88% | 7.0% |
| 20 | 0.08 | 0.49 | 0.16% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.39 | 0.47 | 0.57 | 0.50 | 0.32 | 0.08 | 0.01 | 0.03 | 0.24 | 0.17 | 0.20 | 0.02 | 0.03 | 0.13 | 0.16 | 0.23 | 0.22 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 0.58 | 0.10 |
| 2013 | 0.38 | -2.15 | -2.78 |
| 2014 | -0.20 | 1.16 | 0.61 |
| 2015 | 0.81 | 2.49 | 1.97 |
| 2016 | -0.04 | 0.00 | -0.33 |
| 2017 | -0.45 | -0.11 | -0.63 |
| 2018 | 0.83 | 1.02 | 0.59 |
| 2019 | 0.45 | 1.38 | 0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.20 | 0.23 |
