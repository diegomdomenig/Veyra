# dx_aday_beta_gate__w126_rank

Announcement-day beta: 126-session market beta at the close before a FOMC statement, employment, CPI or PPI release session, zero otherwise (industry-neutral only) [w=126, rank].

Family D, catalogue idea R5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0170 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.19% / -0.07% |
| beta to the equal-weighted market | 0.33 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.81 | 0.93 | 0.27 | -0.32 | -0.00 | 0.17 | -0.14 | -0.24 | -0.02 | -0.25 | 0.00 | 0.13 | -0.04 | 0.04 | -0.01 | 0.93 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.74 | -1.57% | 3.40% | 27.0% |
| 2 | -0.08 | 0.03 | -0.49% | 0.42% | 3.3% |
| 5 | -0.08 | 0.02 | -0.47% | 0.37% | 2.9% |
| 10 | -0.07 | 0.02 | -0.44% | 0.34% | 2.7% |
| 20 | -0.07 | 0.03 | -0.41% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.70 | -0.88 | 0.29 | -0.31 | -1.13 | -0.86 | -1.91 | -0.41 | -0.71 | 0.03 | -0.45 | -0.93 | -0.28 | -0.74 | -2.05 | -1.49 | -0.70 | -0.31 | 0.03 | -0.53 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 3.65 | 0.45 | 0.37 |
| 2013 | 1.78 | 1.03 | 0.90 |
| 2014 | 3.72 | -0.64 | -0.73 |
| 2015 | -0.95 | -1.47 | -1.58 |
| 2016 | 2.10 | 0.49 | 0.42 |
| 2017 | 0.46 | 0.45 | 0.33 |
| 2018 | -1.58 | -0.58 | -0.68 |
| 2019 | 4.23 | 0.53 | 0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.19 | 1.86 | 1.18 |
