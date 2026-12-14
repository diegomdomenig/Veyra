# dx_filing_lag_chg

Minus the reporting lag of the latest 10-K/10-Q (acceptance - period end) against the firm's previous 8 lags of the same form, in units of their std (floor 2 days), from acceptance, held h sessions (a newer filing replaces it) [h=63, rank].

Family D, catalogue idea FB1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.55% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.10 | -0.07 | 0.08 | 0.10 | 0.24 | -0.03 | 0.19 | -0.03 | -0.08 | -0.11 | -0.16 | -0.13 | 0.12 | 0.11 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.01 | -1.05% | 0.79% | 6.3% |
| 2 | -0.73 | 0.00 | -0.81% | 0.57% | 4.5% |
| 5 | -0.59 | 0.05 | -0.66% | 0.47% | 3.8% |
| 10 | -0.46 | 0.12 | -0.52% | 0.41% | 3.3% |
| 20 | -0.28 | 0.25 | -0.32% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.14 | 0.13 | 0.14 | 0.13 | 0.11 | 0.12 | 0.12 | 0.13 | 0.12 | 0.14 | 0.13 | 0.14 | 0.15 | 0.16 | 0.17 | 0.18 | 0.16 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 1.22 | 0.66 |
| 2013 | 0.11 | -0.63 | -1.28 |
| 2014 | 0.31 | 0.89 | 0.32 |
| 2015 | 0.17 | 0.24 | -0.17 |
| 2016 | 0.12 | -0.33 | -0.80 |
| 2017 | 0.07 | 0.45 | -0.16 |
| 2018 | 0.15 | 0.87 | 0.27 |
| 2019 | -0.14 | -0.51 | -1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.14 | 0.35 |
