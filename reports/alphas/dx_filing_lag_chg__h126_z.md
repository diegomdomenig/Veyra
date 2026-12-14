# dx_filing_lag_chg__h126_z

Minus the reporting lag of the latest 10-K/10-Q (acceptance - period end) against the firm's previous 8 lags of the same form, in units of their std (floor 2 days), from acceptance, held h sessions (a newer filing replaces it) [h=126, z].

Family D, catalogue idea FB1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.54% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | 0.12 | -0.09 | 0.07 | 0.12 | 0.26 | -0.03 | 0.20 | -0.05 | -0.09 | -0.14 | -0.18 | -0.16 | 0.14 | 0.13 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.07 | -0.75% | 0.60% | 4.7% |
| 2 | -0.51 | 0.04 | -0.67% | 0.47% | 3.8% |
| 5 | -0.46 | 0.06 | -0.60% | 0.43% | 3.4% |
| 10 | -0.41 | 0.08 | -0.54% | 0.39% | 3.1% |
| 20 | -0.29 | 0.16 | -0.38% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.17 | 0.17 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.17 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 1.50 | 1.01 |
| 2013 | 0.11 | -0.48 | -1.07 |
| 2014 | 0.29 | 0.78 | 0.30 |
| 2015 | 0.30 | -0.30 | -0.63 |
| 2016 | 0.19 | -0.34 | -0.75 |
| 2017 | 0.05 | 0.53 | -0.02 |
| 2018 | 0.13 | 0.71 | 0.17 |
| 2019 | -0.10 | -0.58 | -1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.21 | 0.31 |
