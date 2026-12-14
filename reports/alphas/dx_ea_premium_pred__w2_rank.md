# dx_ea_premium_pred__w2_rank

Announcement premium on predicted dates: +1 from w sessions before the expected date (last year's release + 364 days) through the session after it, until the session after the actual release [w=2, rank].

Family D, catalogue idea EA8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-1.26** |
| Sharpe, net, traded one session later | -1.56 |
| Sharpe, net of the cost model ($100M) | -2.34 |
| annual return, net of 5 bps | -4.24% |
| daily turnover | 33.0% |
| cost-model cost a year | 7.84% |
| long leg / short leg excess return a year | 0.53% / -0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.01 | -0.08 | -0.03 | 0.08 | -0.06 | -0.02 | -0.03 | -0.07 | -0.02 | -0.02 | -0.01 | 0.01 | 0.03 | 0.02 | -1.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.10 | -7.21% | 7.50% | 59.5% |
| 2 | -1.26 | 0.05 | -4.24% | 4.16% | 33.0% |
| 5 | -1.48 | -0.15 | -3.25% | 2.66% | 21.1% |
| 10 | -1.59 | -0.29 | -2.64% | 1.90% | 15.1% |
| 20 | -1.56 | -0.41 | -2.33% | 1.47% | 11.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.22 | -0.22 | -0.21 | -0.20 | -0.25 | -0.44 | -0.56 | -0.51 | -0.31 | -0.22 | -0.26 | -0.20 | -0.09 | -0.25 | -0.07 | 0.03 | -0.09 | 0.13 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.73 | -0.11 | -1.30 |
| 2013 | 0.53 | -0.46 | -2.02 |
| 2014 | -0.40 | 0.01 | -1.39 |
| 2015 | -0.15 | 0.87 | -0.61 |
| 2016 | 0.60 | 1.53 | 0.24 |
| 2017 | 0.18 | -0.55 | -1.81 |
| 2018 | -0.44 | -2.04 | -3.21 |
| 2019 | -0.98 | 1.31 | 0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.55 | 0.12 |
