# dx_ea_premium_pred__w2_z

Announcement premium on predicted dates: +1 from w sessions before the expected date (last year's release + 364 days) through the session after it, until the session after the actual release [w=2, z].

Family D, catalogue idea EA8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-1.06** |
| Sharpe, net, traded one session later | -1.31 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -3.13% |
| daily turnover | 29.0% |
| cost-model cost a year | 6.59% |
| long leg / short leg excess return a year | 1.13% / -0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.01 | -0.08 | -0.03 | 0.09 | -0.04 | -0.01 | -0.02 | -0.05 | -0.02 | -0.02 | -0.02 | 0.02 | 0.03 | 0.02 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.21 | -5.99% | 6.66% | 52.9% |
| 2 | -1.06 | 0.26 | -3.13% | 3.66% | 29.0% |
| 5 | -1.24 | 0.09 | -2.46% | 2.39% | 19.0% |
| 10 | -1.38 | -0.12 | -2.19% | 1.76% | 14.0% |
| 20 | -1.42 | -0.33 | -2.11% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.12 | -0.15 | -0.21 | -0.18 | -0.35 | -0.66 | -0.65 | -0.55 | -0.34 | -0.17 | -0.29 | -0.12 | 0.02 | -0.23 | -0.01 | -0.16 | -0.12 | 0.18 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.46 | -0.13 | -1.45 |
| 2013 | 0.33 | -0.68 | -2.15 |
| 2014 | -0.51 | 0.42 | -1.01 |
| 2015 | -0.51 | 1.25 | -0.20 |
| 2016 | 0.29 | 0.88 | -0.38 |
| 2017 | 0.21 | -0.61 | -1.92 |
| 2018 | -0.62 | -0.51 | -1.71 |
| 2019 | -1.03 | 1.41 | 0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.67 | -0.03 |
