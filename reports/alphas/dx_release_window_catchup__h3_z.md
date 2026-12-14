# dx_release_window_catchup__h3_z

Release-day catch-up (FOMC statement, employment, CPI, PPI sessions): implied move from SPY/TLT exposures estimated on the previous 40 release days minus the actual return, held 3 sessions (daily-close version) [h=3, z].

Family D, catalogue idea R2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year | 0.02% / 0.89% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 41% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | -0.06 | -0.05 | -0.01 | 0.01 | -0.54 | -0.13 | -0.22 | -0.07 | 0.20 | 0.21 | 0.16 | 0.25 | -0.17 | 0.37 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 0.15 | -3.69% | 3.88% | 30.8% |
| 2 | -0.43 | 0.52 | -1.21% | 2.40% | 19.0% |
| 5 | -0.26 | 0.44 | -0.72% | 1.70% | 13.5% |
| 10 | -0.19 | 0.35 | -0.54% | 1.29% | 10.3% |
| 20 | -0.12 | 0.30 | -0.35% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.02 | -0.21 | -0.07 | -0.09 | -0.23 | -0.34 | -0.26 | -0.28 | -0.15 | 0.01 | 0.11 | 0.05 | 0.04 | -0.10 | -0.05 | -0.01 | -0.02 | -0.14 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.62 | 1.92 | 1.38 |
| 2013 | 0.68 | 0.07 | -0.44 |
| 2014 | 0.93 | 1.52 | 1.00 |
| 2015 | 0.75 | -0.98 | -1.30 |
| 2016 | -0.12 | 1.68 | 1.29 |
| 2017 | -0.05 | -1.27 | -1.62 |
| 2018 | -0.24 | -0.64 | -1.02 |
| 2019 | -0.01 | 1.22 | 0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.47 | 0.55 |
