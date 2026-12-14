# dx_filing_day_copycat__h3_z

13F filing-day copycat: new positions of active filers (value over market cap x filer AUM percentile), summed over the 3 sessions since the filing became public [h=3, z].

Family D, catalogue idea O5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.66 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0064 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | -0.01% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 5% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.05 | -0.14 | 0.07 | 0.35 | 0.22 | -0.07 | 0.20 | -0.00 | -0.19 | -0.14 | -0.14 | -0.06 | 0.11 | 0.24 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.73 | -0.20% | 0.41% | 3.2% |
| 2 | -0.21 | 0.16 | -0.37% | 0.41% | 3.3% |
| 5 | -0.42 | -0.09 | -0.79% | 0.36% | 2.9% |
| 10 | -0.56 | -0.25 | -1.05% | 0.34% | 2.7% |
| 20 | -0.64 | -0.33 | -1.21% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.27 | 0.16 | -0.01 | -0.09 | -0.03 | 0.08 | 0.50 | 0.61 | 0.26 | 0.02 | -0.89 | -0.44 | -0.27 | 0.06 | 0.30 | 0.55 | 0.26 | 0.09 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | 0.79 | 0.40 |
| 2013 | 0.91 | 1.41 | 1.00 |
| 2014 | 2.04 | 0.41 | 0.02 |
| 2015 | 1.46 | -0.89 | -1.27 |
| 2016 | 0.46 | -0.51 | -0.82 |
| 2017 | 1.62 | 0.07 | -0.32 |
| 2018 | -1.18 | 0.14 | -0.26 |
| 2019 | -0.41 | 0.23 | -0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.10 | 0.41 | 0.30 |
