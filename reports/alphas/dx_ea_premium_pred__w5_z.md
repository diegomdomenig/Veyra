# dx_ea_premium_pred__w5_z

Announcement premium on predicted dates: +1 from w sessions before the expected date (last year's release + 364 days) through the session after it, until the session after the actual release [w=5, z].

Family D, catalogue idea EA8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -2.69% |
| daily turnover | 24.7% |
| cost-model cost a year | 5.18% |
| long leg / short leg excess return a year | 1.07% / -0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.01 | -0.08 | -0.02 | 0.10 | -0.04 | 0.01 | -0.02 | -0.11 | -0.03 | -0.02 | -0.03 | -0.00 | 0.04 | 0.03 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | 0.23 | -4.46% | 4.99% | 39.6% |
| 2 | -0.91 | 0.23 | -2.69% | 3.11% | 24.7% |
| 5 | -1.04 | 0.12 | -2.23% | 2.23% | 17.7% |
| 10 | -1.19 | -0.05 | -2.02% | 1.69% | 13.4% |
| 20 | -1.25 | -0.23 | -1.93% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.20 | -0.17 | -0.24 | -0.16 | -0.23 | -0.46 | -0.41 | -0.52 | -0.40 | -0.42 | -0.32 | -0.26 | -0.18 | -0.24 | -0.19 | -0.13 | -0.15 | -0.08 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | 0.68 | -0.44 |
| 2013 | -0.05 | -0.50 | -1.82 |
| 2014 | -0.46 | 0.63 | -0.53 |
| 2015 | 0.18 | 0.42 | -0.76 |
| 2016 | 0.54 | 2.02 | 0.83 |
| 2017 | 0.21 | -0.24 | -1.37 |
| 2018 | -0.99 | -1.84 | -2.88 |
| 2019 | -0.71 | 0.80 | -0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.31 | -0.12 |
