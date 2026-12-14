# dx_release_window_catchup__h2_z

Release-day catch-up (FOMC statement, employment, CPI, PPI sessions): implied move from SPY/TLT exposures estimated on the previous 40 release days minus the actual return, held 2 sessions (daily-close version) [h=2, z].

Family D, catalogue idea R2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 7.6% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year | 0.14% / 0.86% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 31% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | -0.07 | -0.04 | -0.02 | 0.01 | -0.58 | -0.11 | -0.25 | -0.08 | 0.22 | 0.22 | 0.18 | 0.26 | -0.18 | 0.42 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.17 | -3.70% | 3.92% | 31.1% |
| 2 | -0.41 | 0.48 | -1.14% | 2.24% | 17.8% |
| 5 | -0.24 | 0.40 | -0.69% | 1.57% | 12.5% |
| 10 | -0.15 | 0.34 | -0.44% | 1.20% | 9.5% |
| 20 | -0.07 | 0.31 | -0.22% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.04 | -0.18 | -0.13 | -0.15 | -0.05 | -0.30 | -0.44 | -0.28 | -0.25 | -0.05 | 0.08 | 0.16 | 0.14 | -0.26 | -0.09 | 0.12 | 0.02 | -0.17 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.67 | 1.89 | 1.37 |
| 2013 | 0.88 | 0.01 | -0.47 |
| 2014 | 1.62 | 1.64 | 1.14 |
| 2015 | 0.17 | -0.91 | -1.22 |
| 2016 | -0.28 | 1.58 | 1.22 |
| 2017 | 0.62 | -1.14 | -1.47 |
| 2018 | -0.03 | -0.66 | -1.01 |
| 2019 | 0.30 | 1.22 | 0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.59 | 0.76 |
