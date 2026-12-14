# dx_filing_day_copycat__h12_z

13F filing-day copycat: new positions of active filers (value over market cap x filer AUM percentile), summed over the 12 sessions since the filing became public [h=12, z].

Family D, catalogue idea O5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.13% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | 0.06 | -0.10 | 0.05 | 0.31 | 0.20 | -0.05 | 0.18 | 0.01 | -0.17 | -0.15 | -0.14 | -0.08 | 0.11 | 0.20 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.57 | -0.08% | 0.46% | 3.6% |
| 2 | -0.08 | 0.33 | -0.14% | 0.46% | 3.7% |
| 5 | -0.16 | 0.22 | -0.28% | 0.42% | 3.4% |
| 10 | -0.28 | 0.07 | -0.51% | 0.38% | 3.0% |
| 20 | -0.43 | -0.11 | -0.80% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.16 | -0.03 | 0.02 | 0.08 | -0.04 | 0.05 | 0.21 | 0.06 | 0.06 | 0.03 | 0.01 | 0.16 | 0.11 | 0.39 | 0.34 | 0.26 | 0.24 | 0.16 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | 0.60 | 0.18 |
| 2013 | 0.50 | 1.24 | 0.80 |
| 2014 | 0.85 | 0.72 | 0.29 |
| 2015 | 0.66 | -0.82 | -1.24 |
| 2016 | -0.37 | -0.43 | -0.77 |
| 2017 | 0.54 | 0.60 | 0.18 |
| 2018 | -0.17 | 0.76 | 0.34 |
| 2019 | 0.21 | 0.25 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.28 | 0.23 |
