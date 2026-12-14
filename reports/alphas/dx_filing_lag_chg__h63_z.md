# dx_filing_lag_chg__h63_z

Minus the reporting lag of the latest 10-K/10-Q (acceptance - period end) against the firm's previous 8 lags of the same form, in units of their std (floor 2 days), from acceptance, held h sessions (a newer filing replaces it) [h=63, z].

Family D, catalogue idea FB1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.53% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.11 | -0.08 | 0.07 | 0.11 | 0.26 | -0.02 | 0.18 | -0.05 | -0.09 | -0.14 | -0.16 | -0.15 | 0.12 | 0.12 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.17 | -0.87% | 0.84% | 6.6% |
| 2 | -0.55 | 0.10 | -0.71% | 0.59% | 4.7% |
| 5 | -0.48 | 0.09 | -0.63% | 0.49% | 3.9% |
| 10 | -0.43 | 0.08 | -0.57% | 0.43% | 3.4% |
| 20 | -0.34 | 0.13 | -0.44% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.15 | 0.15 | 0.15 | 0.13 | 0.12 | 0.13 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 | 0.14 | 0.15 | 0.15 | 0.14 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 1.36 | 0.85 |
| 2013 | 0.01 | -0.87 | -1.47 |
| 2014 | 0.38 | 1.19 | 0.67 |
| 2015 | 0.21 | -0.44 | -0.78 |
| 2016 | 0.23 | -0.22 | -0.65 |
| 2017 | 0.09 | 0.50 | -0.06 |
| 2018 | 0.18 | 0.79 | 0.22 |
| 2019 | -0.17 | -0.77 | -1.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.16 | 0.37 |
