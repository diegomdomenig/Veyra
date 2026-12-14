# dx_aday_beta_gate

Announcement-day beta: 252-session market beta at the close before a FOMC statement, employment, CPI or PPI release session, zero otherwise (industry-neutral only) [w=252, rank].

Family D, catalogue idea R5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0181 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0181 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.09% / -0.05% |
| beta to the equal-weighted market | 0.33 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.81 | 0.94 | 0.27 | -0.33 | 0.01 | 0.18 | -0.13 | -0.24 | -0.01 | -0.24 | 0.00 | 0.12 | -0.06 | 0.04 | -0.00 | 0.95 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.76 | -1.51% | 3.39% | 26.9% |
| 2 | -0.08 | 0.01 | -0.50% | 0.32% | 2.5% |
| 5 | -0.09 | 0.00 | -0.52% | 0.29% | 2.3% |
| 10 | -0.09 | 0.00 | -0.52% | 0.28% | 2.2% |
| 20 | -0.09 | -0.00 | -0.55% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.81 | -1.01 | 0.08 | -0.32 | -1.00 | -0.87 | -1.72 | -0.35 | -0.75 | 0.10 | -0.41 | -0.84 | -0.27 | -0.64 | -1.71 | -1.47 | -0.79 | -0.31 | 0.20 | -0.58 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 3.93 | 0.55 | 0.46 |
| 2013 | 1.93 | 0.84 | 0.71 |
| 2014 | 3.50 | -0.74 | -0.84 |
| 2015 | -1.11 | -1.33 | -1.44 |
| 2016 | 2.53 | 0.42 | 0.36 |
| 2017 | 0.58 | 0.43 | 0.30 |
| 2018 | -1.21 | -0.55 | -0.65 |
| 2019 | 4.20 | 0.54 | 0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.20 | 1.99 | 1.37 |
