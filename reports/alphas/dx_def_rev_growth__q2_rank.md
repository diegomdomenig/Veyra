# dx_def_rev_growth__q2_rank

Deferred-revenue growth: (change in current + non-current deferred revenue / contract liabilities over q quarters) / TTM revenue, minus TTM revenue growth over the same q quarters; comparisons straddling 2018-01-01 (ASC 606) dropped [q=2, rank].

Family D, catalogue idea FN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -2.40 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year | 1.87% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 29% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.04 | -0.10 | 0.02 | -0.03 | -0.12 | -0.30 | -0.03 | -0.19 | 0.02 | 0.14 | 0.14 | 0.13 | 0.16 | -0.34 | 0.22 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.35 | 0.42% | 0.60% | 4.8% |
| 2 | -0.46 | -0.25 | -1.37% | 0.39% | 3.1% |
| 5 | -0.46 | -0.25 | -1.35% | 0.36% | 2.8% |
| 10 | -0.45 | -0.25 | -1.33% | 0.34% | 2.7% |
| 20 | -0.42 | -0.23 | -1.24% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.50 | -0.50 | -0.50 | -0.46 | -0.45 | -0.44 | -0.39 | -0.38 | -0.38 | -0.37 | -0.35 | -0.38 | -0.39 | -0.41 | -0.44 | -0.44 | -0.43 | -0.41 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.38 | 0.30 | 0.07 |
| 2013 | 0.18 | 0.60 | 0.32 |
| 2014 | -0.51 | -1.15 | -1.41 |
| 2015 | -0.82 | -0.66 | -0.90 |
| 2016 | 0.70 | 1.34 | 1.15 |
| 2017 | -1.64 | -0.62 | -0.90 |
| 2018 | -1.10 | 1.96 | 1.69 |
| 2019 | -0.49 | -0.51 | -0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.77 | -0.44 | -0.34 |
