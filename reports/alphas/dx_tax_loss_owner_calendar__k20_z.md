# dx_tax_loss_owner_calendar__k20_z

Tax-loss calendar: short year-to-date losers x mutual-fund-adviser 13F share from Oct 15, x retail share (1 - 13F share) from Dec 10; long the same scores (frozen at the month's last close) for the first 20 sessions of November / January [k=20, z].

Family D, catalogue idea F6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | 0.00% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 26% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.00 | -0.02 | 0.03 | -0.01 | -0.17 | -0.00 | -0.05 | 0.02 | 0.09 | 0.06 | 0.07 | 0.02 | -0.07 | 0.04 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.08 | -0.71% | 0.51% | 4.0% |
| 2 | -0.69 | -0.33 | -1.77% | 0.68% | 5.4% |
| 5 | -0.64 | -0.29 | -1.60% | 0.63% | 5.0% |
| 10 | -0.56 | -0.24 | -1.42% | 0.57% | 4.5% |
| 20 | -0.53 | -0.24 | -1.41% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.54 | -0.54 | -0.43 | -0.41 | -0.38 | -0.11 | -0.34 | -0.21 | 0.17 | -0.07 | -0.12 | 0.17 | -0.04 | 0.32 | 0.37 | 0.28 | 0.26 | 0.38 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | 0.35 | -0.04 |
| 2013 | -0.01 | -0.65 | -1.10 |
| 2014 | -0.59 | -0.86 | -1.26 |
| 2015 | -0.33 | -0.79 | -1.16 |
| 2016 | -0.18 | 0.17 | -0.15 |
| 2017 | 0.28 | 0.62 | 0.25 |
| 2018 | -1.18 | 0.05 | -0.28 |
| 2019 | -0.11 | 0.24 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.64 | -0.36 |
