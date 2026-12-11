# mom_ind_1m.vol

Industry 1-month return (industries continue at 1 month).

Family C, catalogue idea C3; neutralisation: market+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 6.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | -0.04% / 0.08% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | 0.00 | 0.08 | 0.06 | -0.09 | 0.41 | 0.19 | 0.19 | 0.04 | -0.14 | -0.20 | -0.18 | -0.13 | 0.09 | 0.26 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.16 | -4.71% | 3.98% | 31.6% |
| 2 | -0.94 | -0.24 | -2.78% | 1.81% | 14.4% |
| 5 | -0.75 | -0.23 | -2.25% | 1.32% | 10.5% |
| 10 | -0.56 | -0.14 | -1.74% | 1.06% | 8.4% |
| 20 | -0.33 | 0.02 | -1.05% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.30 | -0.23 | -0.38 | -0.35 | -0.27 | -0.20 | -0.12 | -0.19 | -0.20 | -0.16 | -0.16 | -0.10 | -0.05 | -0.08 | -0.04 | -0.06 | 0.07 | 0.17 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | -0.67 | -1.05 |
| 2013 | 0.69 | 1.22 | 0.78 |
| 2014 | -0.04 | 1.07 | 0.79 |
| 2015 | -0.99 | -0.24 | -0.56 |
| 2016 | -1.28 | -0.26 | -0.61 |
| 2017 | -0.39 | -0.09 | -0.42 |
| 2018 | 0.23 | -0.04 | -0.38 |
| 2019 | -1.17 | -0.81 | -1.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.44 | -0.29 |
