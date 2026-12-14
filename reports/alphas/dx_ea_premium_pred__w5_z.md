# dx_ea_premium_pred__w5_z

Announcement premium on predicted dates: +1 from w sessions before the expected date (last year's release + 364 days) through the session after it, until the session after the actual release [w=5, z].

Family D, catalogue idea EA8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-1.05** |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -1.77 |
| annual return, net of 5 bps | -3.21% |
| daily turnover | 25.3% |
| cost-model cost a year | 5.36% |
| long leg / short leg excess return a year | 0.67% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.00 | -0.08 | -0.02 | 0.10 | -0.05 | 0.00 | -0.02 | -0.10 | -0.03 | -0.03 | -0.01 | -0.01 | 0.04 | 0.03 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | 0.03 | -5.25% | 5.09% | 40.4% |
| 2 | -1.05 | 0.08 | -3.21% | 3.19% | 25.3% |
| 5 | -1.16 | -0.01 | -2.55% | 2.28% | 18.1% |
| 10 | -1.27 | -0.13 | -2.19% | 1.71% | 13.6% |
| 20 | -1.31 | -0.28 | -2.01% | 1.34% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.20 | -0.17 | -0.22 | -0.19 | -0.24 | -0.42 | -0.40 | -0.42 | -0.37 | -0.43 | -0.36 | -0.28 | -0.20 | -0.26 | -0.16 | -0.15 | -0.16 | -0.10 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.05 | 0.21 | -0.81 |
| 2013 | 0.01 | -0.60 | -1.96 |
| 2014 | -0.34 | 0.52 | -0.65 |
| 2015 | 0.22 | 0.37 | -0.82 |
| 2016 | 0.31 | 2.08 | 0.89 |
| 2017 | 0.32 | -0.23 | -1.34 |
| 2018 | -0.80 | -2.26 | -3.31 |
| 2019 | -0.73 | 0.68 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.27 | -0.05 |
