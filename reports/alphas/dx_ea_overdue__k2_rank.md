# dx_ea_overdue__k2_rank

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=2, rank].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year | 0.12% / 0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.02 | 0.07 | -0.01 | -0.09 | 0.03 | 0.02 | 0.01 | 0.08 | 0.00 | -0.01 | 0.03 | -0.06 | -0.02 | 0.02 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.28 | -3.46% | 4.95% | 39.3% |
| 2 | -0.41 | 0.15 | -1.98% | 2.43% | 19.3% |
| 5 | -0.38 | 0.08 | -1.47% | 1.54% | 12.2% |
| 10 | -0.26 | 0.17 | -0.79% | 1.05% | 8.4% |
| 20 | -0.13 | 0.26 | -0.32% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.07 | 0.21 | 0.38 | 0.46 | 0.35 | 0.22 | 0.09 | 0.01 | -0.00 | 0.08 | -0.03 | -0.01 | -0.19 | -0.13 | -0.11 | -0.04 | -0.05 | -0.12 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | 0.26 | -0.16 |
| 2013 | 0.21 | -2.52 | -3.07 |
| 2014 | -0.48 | 1.25 | 0.81 |
| 2015 | 0.87 | 1.98 | 1.54 |
| 2016 | 0.21 | 0.08 | -0.20 |
| 2017 | -0.11 | -0.74 | -1.17 |
| 2018 | 1.09 | 0.61 | 0.27 |
| 2019 | 0.43 | 0.69 | 0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.22 | 0.26 |
