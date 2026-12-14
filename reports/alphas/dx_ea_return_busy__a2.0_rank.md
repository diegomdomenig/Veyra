# dx_ea_return_busy__a2.0_rank

Library ea_return (market-relative return of the announcement session and the next, held 63 sessions) times 1 + a(b - 0.5), b = percentile of that session's number of universe announcements among the previous year's sessions (catalogue section 4, interaction 4) [a=2.0, rank].

Family D, catalogue idea EA1x4.4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year | 0.96% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | 0.06 | 0.05 | 0.00 | -0.08 | 0.41 | 0.14 | 0.06 | 0.14 | -0.12 | -0.18 | -0.07 | -0.13 | 0.09 | 0.24 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.68 | -0.21% | 1.01% | 8.0% |
| 2 | -0.31 | 0.19 | -0.49% | 0.54% | 4.3% |
| 5 | -0.36 | 0.09 | -0.59% | 0.50% | 3.9% |
| 10 | -0.39 | 0.04 | -0.65% | 0.47% | 3.7% |
| 20 | -0.34 | 0.05 | -0.59% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.39 | 0.38 | 0.36 | 0.34 | 0.36 | 0.36 | 0.30 | 0.30 | 0.29 | 0.28 | 0.29 | 0.27 | 0.27 | 0.23 | 0.21 | 0.20 | 0.17 | 0.17 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | -0.69 | -1.47 |
| 2013 | 0.46 | 0.53 | -0.41 |
| 2014 | 0.51 | 1.26 | 0.41 |
| 2015 | 1.27 | 2.82 | 1.93 |
| 2016 | 0.05 | -0.47 | -1.27 |
| 2017 | 0.31 | 1.65 | 0.76 |
| 2018 | 0.41 | 0.76 | -0.02 |
| 2019 | 0.30 | 0.06 | -0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.78 | 0.25 |
