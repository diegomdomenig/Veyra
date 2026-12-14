# dx_tax_loss_owner_calendar__k10_z

Tax-loss calendar: short year-to-date losers x mutual-fund-adviser 13F share from Oct 15, x retail share (1 - 13F share) from Dec 10; long the same scores (frozen at the month's last close) for the first 10 sessions of November / January [k=10, z].

Family D, catalogue idea F6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year | 0.10% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 18% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.01 | -0.05 | 0.05 | 0.02 | -0.03 | 0.01 | 0.01 | 0.01 | 0.03 | 0.00 | 0.03 | -0.03 | -0.04 | 0.01 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.06 | -0.47% | 0.49% | 3.9% |
| 2 | -0.70 | -0.33 | -1.78% | 0.68% | 5.4% |
| 5 | -0.64 | -0.29 | -1.63% | 0.64% | 5.1% |
| 10 | -0.58 | -0.25 | -1.54% | 0.63% | 5.0% |
| 20 | -0.50 | -0.20 | -1.48% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.53 | -0.74 | -0.43 | -0.52 | -0.57 | 0.06 | -0.12 | -0.14 | 0.33 | 0.22 | -0.01 | 0.41 | 0.17 | 0.61 | 0.74 | 0.35 | 0.23 | 0.45 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | 0.27 | -0.15 |
| 2013 | -0.06 | -0.30 | -0.79 |
| 2014 | -0.42 | -0.35 | -0.82 |
| 2015 | -0.06 | -0.92 | -1.32 |
| 2016 | 0.47 | 0.55 | 0.15 |
| 2017 | -0.32 | 0.10 | -0.41 |
| 2018 | -0.40 | 0.67 | 0.30 |
| 2019 | -0.67 | 0.29 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.43 | -0.17 |
