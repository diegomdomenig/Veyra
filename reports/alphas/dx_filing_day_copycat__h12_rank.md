# dx_filing_day_copycat__h12_rank

13F filing-day copycat: new positions of active filers (value over market cap x filer AUM percentile), summed over the 12 sessions since the filing became public [h=12, rank].

Family D, catalogue idea O5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **0.23** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.65% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.05 | -0.06 | 0.06 | 0.33 | 0.30 | -0.04 | 0.29 | 0.01 | -0.19 | -0.17 | -0.11 | -0.11 | 0.10 | 0.27 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.49 | -0.20% | 0.45% | 3.5% |
| 2 | -0.19 | -0.03 | -1.45% | 0.94% | 7.4% |
| 5 | -0.21 | 0.06 | -0.63% | 0.55% | 4.4% |
| 10 | 0.14 | 0.61 | 0.21% | 0.43% | 3.4% |
| 20 | 0.23 | 0.69 | 0.34% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.54 | 0.31 | 0.35 | 0.25 | 0.13 | 0.12 | 0.21 | 0.10 | 0.07 | 0.07 | 0.05 | 0.08 | -0.02 | 0.15 | 0.08 | 0.06 | 0.18 | 0.13 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.39 | 0.91 | 0.42 |
| 2013 | 1.14 | 2.11 | 1.58 |
| 2014 | 1.43 | 1.68 | 1.24 |
| 2015 | 1.13 | -0.20 | -0.64 |
| 2016 | 0.65 | -0.50 | -0.86 |
| 2017 | 0.17 | 0.61 | 0.10 |
| 2018 | 0.65 | 1.45 | 0.92 |
| 2019 | -0.21 | 0.25 | -0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.71 | 0.37 |
