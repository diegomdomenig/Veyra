# dx_filing_day_copycat

13F filing-day copycat: new positions of active filers (value over market cap x filer AUM percentile), summed over the 6 sessions since the filing became public [h=6, rank].

Family D, catalogue idea O5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 3.63 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0088 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.64% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.05 | -0.07 | 0.06 | 0.32 | 0.30 | -0.04 | 0.29 | 0.02 | -0.19 | -0.17 | -0.11 | -0.10 | 0.10 | 0.27 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.61 | -0.20% | 0.42% | 3.3% |
| 2 | -0.26 | -0.12 | -2.15% | 0.95% | 7.5% |
| 5 | -0.16 | 0.09 | -0.53% | 0.58% | 4.6% |
| 10 | 0.12 | 0.58 | 0.18% | 0.43% | 3.4% |
| 20 | 0.23 | 0.69 | 0.33% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.68 | 0.45 | 0.40 | 0.32 | 0.36 | 0.23 | 0.42 | 0.17 | 0.26 | 0.13 | -0.12 | 0.00 | 0.00 | 0.01 | -0.11 | 0.03 | 0.24 | 0.17 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 1.13 | 0.64 |
| 2013 | 1.47 | 2.17 | 1.63 |
| 2014 | 2.04 | 1.72 | 1.27 |
| 2015 | 1.21 | -0.11 | -0.55 |
| 2016 | 0.77 | -0.52 | -0.87 |
| 2017 | 0.59 | 0.48 | -0.04 |
| 2018 | 0.32 | 1.42 | 0.87 |
| 2019 | 0.40 | 0.08 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 1.11 | 0.76 |
