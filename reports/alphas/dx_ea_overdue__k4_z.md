# dx_ea_overdue__k4_z

Overdue release: -1 from the k-th session after the expected date (last year's release + 364 days) until the name releases (at most 30 sessions) [k=4, z].

Family D, catalogue idea EA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | -0.07% / 0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.02 | 0.06 | -0.02 | -0.08 | 0.03 | 0.03 | 0.00 | 0.08 | 0.01 | -0.01 | 0.04 | -0.05 | -0.02 | 0.02 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.01 | -5.41% | 5.06% | 40.2% |
| 2 | -0.61 | -0.13 | -3.23% | 2.29% | 18.1% |
| 5 | -0.50 | -0.10 | -2.15% | 1.46% | 11.6% |
| 10 | -0.31 | 0.05 | -1.11% | 1.02% | 8.1% |
| 20 | -0.14 | 0.18 | -0.42% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.14 | 0.38 | 0.43 | 0.26 | 0.24 | -0.02 | -0.05 | -0.08 | -0.05 | 0.02 | -0.16 | -0.15 | -0.31 | -0.15 | -0.14 | -0.10 | -0.10 | -0.19 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.40 | 0.04 | -0.31 |
| 2013 | -0.05 | -2.19 | -2.67 |
| 2014 | -0.56 | 0.94 | 0.57 |
| 2015 | 0.73 | 2.28 | 1.89 |
| 2016 | 0.10 | -0.02 | -0.25 |
| 2017 | 0.04 | -0.90 | -1.26 |
| 2018 | 1.12 | 0.35 | 0.07 |
| 2019 | 0.45 | 0.66 | 0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.12 | 0.28 |
