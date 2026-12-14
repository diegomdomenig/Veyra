# dx_release_window_catchup__h1_z

Release-day catch-up (FOMC statement, employment, CPI, PPI sessions): implied move from SPY/TLT exposures estimated on the previous 40 release days minus the actual return, held 1 sessions (daily-close version) [h=1, z].

Family D, catalogue idea R2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0039 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year | 0.27% / 0.96% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 17% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | -0.07 | -0.03 | -0.03 | 0.00 | -0.59 | -0.09 | -0.26 | -0.08 | 0.24 | 0.22 | 0.17 | 0.25 | -0.18 | 0.43 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.03 | -0.11 | -4.26% | 4.07% | 32.3% |
| 2 | -0.22 | 0.53 | -0.63% | 1.85% | 14.7% |
| 5 | -0.09 | 0.45 | -0.25% | 1.31% | 10.4% |
| 10 | -0.01 | 0.41 | -0.04% | 1.04% | 8.3% |
| 20 | 0.03 | 0.38 | 0.09% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.38 | -0.33 | 0.10 | -0.34 | -0.07 | -0.14 | -0.38 | -0.47 | -0.15 | -0.15 | 0.16 | -0.00 | 0.45 | -0.21 | -0.28 | 0.15 | 0.33 | -0.19 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | 1.96 | 1.48 |
| 2013 | 0.17 | -0.03 | -0.47 |
| 2014 | 2.36 | 1.85 | 1.40 |
| 2015 | -0.18 | -0.97 | -1.26 |
| 2016 | -0.60 | 1.39 | 1.07 |
| 2017 | 0.96 | -0.73 | -1.04 |
| 2018 | -0.78 | -0.74 | -1.05 |
| 2019 | 1.10 | 1.35 | 1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.36 | 0.91 |
