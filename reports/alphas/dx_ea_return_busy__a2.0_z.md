# dx_ea_return_busy__a2.0_z

Library ea_return (market-relative return of the announcement session and the next, held 63 sessions) times 1 + a(b - 0.5), b = percentile of that session's number of universe announcements among the previous year's sessions (catalogue section 4, interaction 4) [a=2.0, z].

Family D, catalogue idea EA1x4.4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.64 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year | 0.88% / 0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.09 | 0.03 | 0.02 | -0.07 | 0.41 | 0.14 | 0.05 | 0.13 | -0.12 | -0.18 | -0.07 | -0.13 | 0.09 | 0.24 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.64 | -0.03% | 1.08% | 8.6% |
| 2 | -0.25 | 0.14 | -0.53% | 0.59% | 4.7% |
| 5 | -0.31 | 0.05 | -0.68% | 0.54% | 4.3% |
| 10 | -0.33 | 0.01 | -0.73% | 0.49% | 3.9% |
| 20 | -0.26 | 0.05 | -0.59% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.40 | 0.38 | 0.36 | 0.33 | 0.35 | 0.35 | 0.30 | 0.30 | 0.30 | 0.29 | 0.29 | 0.27 | 0.27 | 0.23 | 0.21 | 0.20 | 0.18 | 0.18 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | -0.79 | -1.41 |
| 2013 | 0.47 | 0.90 | 0.20 |
| 2014 | 0.54 | 0.86 | 0.16 |
| 2015 | 1.24 | 2.17 | 1.49 |
| 2016 | 0.12 | -0.44 | -1.10 |
| 2017 | 0.33 | 1.76 | 1.05 |
| 2018 | 0.46 | 1.02 | 0.43 |
| 2019 | 0.19 | -0.08 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.81 | 0.26 |
