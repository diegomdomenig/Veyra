# dx_filing_day_copycat__h6_z

13F filing-day copycat: new positions of active filers (value over market cap x filer AUM percentile), summed over the 6 sessions since the filing became public [h=6, z].

Family D, catalogue idea O5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.08% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 10% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.06 | -0.12 | 0.06 | 0.32 | 0.21 | -0.05 | 0.18 | 0.01 | -0.18 | -0.15 | -0.13 | -0.07 | 0.11 | 0.21 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.62 | -0.15% | 0.42% | 3.3% |
| 2 | -0.12 | 0.27 | -0.22% | 0.45% | 3.6% |
| 5 | -0.29 | 0.07 | -0.52% | 0.39% | 3.1% |
| 10 | -0.45 | -0.12 | -0.84% | 0.36% | 2.8% |
| 20 | -0.58 | -0.27 | -1.09% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.09 | 0.08 | 0.04 | 0.20 | 0.29 | 0.17 | 0.26 | -0.14 | -0.07 | -0.11 | -0.41 | -0.08 | 0.15 | 0.17 | 0.20 | 0.21 | 0.47 | 0.42 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.77 | 0.36 |
| 2013 | 0.79 | 1.35 | 0.92 |
| 2014 | 0.85 | 0.63 | 0.20 |
| 2015 | 0.50 | -0.75 | -1.16 |
| 2016 | -0.71 | -0.56 | -0.89 |
| 2017 | 0.82 | 0.39 | -0.03 |
| 2018 | 0.04 | 0.52 | 0.10 |
| 2019 | 0.07 | 0.20 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.41 | -0.05 |
