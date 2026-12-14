# dx_ea_premium_pred__w10_z

Announcement premium on predicted dates: +1 from w sessions before the expected date (last year's release + 364 days) through the session after it, until the session after the actual release [w=10, z].

Family D, catalogue idea EA8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.93** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -2.27% |
| daily turnover | 19.1% |
| cost-model cost a year | 3.65% |
| long leg / short leg excess return a year | 0.90% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.00 | -0.09 | 0.01 | 0.11 | -0.05 | 0.01 | -0.01 | -0.13 | -0.03 | -0.02 | -0.02 | -0.01 | 0.04 | 0.03 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 0.17 | -3.39% | 3.58% | 28.4% |
| 2 | -0.93 | 0.16 | -2.27% | 2.40% | 19.1% |
| 5 | -1.02 | 0.02 | -2.07% | 1.86% | 14.8% |
| 10 | -1.15 | -0.12 | -1.94% | 1.48% | 11.8% |
| 20 | -1.20 | -0.26 | -1.84% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.20 | -0.25 | -0.25 | -0.24 | -0.21 | -0.28 | -0.24 | -0.27 | -0.20 | -0.21 | -0.29 | -0.33 | -0.28 | -0.30 | -0.29 | -0.25 | -0.23 | -0.17 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.19 | 0.31 | -0.67 |
| 2013 | -0.16 | -0.31 | -1.61 |
| 2014 | 0.09 | 1.20 | 0.08 |
| 2015 | -0.10 | 0.14 | -0.97 |
| 2016 | 0.56 | 2.49 | 1.34 |
| 2017 | 0.06 | -0.09 | -1.21 |
| 2018 | -1.53 | -2.32 | -3.35 |
| 2019 | -0.26 | 0.03 | -0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.14 | -0.25 |
