# dx_tax_loss_owner_calendar

Tax-loss calendar: short year-to-date losers x mutual-fund-adviser 13F share from Oct 15, x retail share (1 - 13F share) from Dec 10; long the same scores (frozen at the month's last close) for the first 10 sessions of November / January [k=10, rank].

Family D, catalogue idea F6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.74 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -2.17% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.57% |
| long leg / short leg excess return a year | 1.20% / -2.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.02 | 0.01 | 0.02 | -0.00 | -0.08 | 0.00 | -0.06 | -0.03 | -0.01 | 0.01 | 0.01 | 0.07 | -0.06 | 0.02 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.08 | -0.64% | 0.50% | 4.0% |
| 2 | -0.60 | -0.42 | -4.98% | 1.28% | 10.2% |
| 5 | -0.41 | -0.23 | -3.13% | 1.15% | 9.1% |
| 10 | -0.33 | -0.14 | -2.17% | 1.01% | 8.0% |
| 20 | -0.33 | -0.09 | -1.47% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.67 | -0.92 | -0.59 | -0.56 | -0.63 | 0.06 | -0.16 | -0.17 | 0.32 | 0.22 | 0.07 | 0.55 | 0.33 | 0.62 | 0.62 | 0.33 | 0.24 | 0.52 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | 1.04 | 0.72 |
| 2013 | -0.26 | -0.47 | -0.65 |
| 2014 | -0.54 | -1.20 | -1.47 |
| 2015 | -0.14 | -0.98 | -1.31 |
| 2016 | 0.29 | -0.49 | -0.64 |
| 2017 | -0.54 | -0.62 | -0.80 |
| 2018 | -0.33 | 1.49 | 1.33 |
| 2019 | -1.26 | 0.05 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.66 | -0.15 |
