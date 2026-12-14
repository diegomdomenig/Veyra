# dx_ea_overdue__k4_z

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=4, z].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year | 0.34% / 1.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 60% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.05 | 0.05 | -0.01 | -0.08 | 0.05 | 0.02 | 0.01 | 0.09 | 0.02 | -0.04 | 0.05 | -0.05 | -0.04 | 0.03 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.85 | -0.40% | 3.91% | 31.0% |
| 2 | 0.05 | 0.57 | 0.20% | 1.64% | 13.0% |
| 5 | 0.15 | 0.58 | 0.44% | 1.07% | 8.5% |
| 10 | 0.18 | 0.56 | 0.47% | 0.77% | 6.1% |
| 20 | 0.13 | 0.47 | 0.31% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.19 | 0.49 | 0.47 | 0.24 | 0.18 | 0.11 | -0.14 | -0.00 | 0.10 | 0.24 | 0.17 | 0.19 | -0.04 | 0.04 | 0.18 | 0.16 | 0.26 | 0.36 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.40 | 0.37 | -0.01 |
| 2013 | 0.15 | -2.05 | -2.57 |
| 2014 | -0.59 | 0.88 | 0.44 |
| 2015 | 0.71 | 2.43 | 1.98 |
| 2016 | -0.56 | 0.82 | 0.50 |
| 2017 | -0.34 | -0.19 | -0.57 |
| 2018 | 0.28 | 0.65 | 0.31 |
| 2019 | 1.09 | 1.15 | 0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.02 | 0.04 |
