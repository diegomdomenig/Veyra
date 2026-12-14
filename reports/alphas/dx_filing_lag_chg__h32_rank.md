# dx_filing_lag_chg__h32_rank

Minus the reporting lag of the latest 10-K/10-Q (acceptance - period end) against the firm's previous 8 lags of the same form, in units of their std (floor 2 days), from acceptance, held h sessions (a newer filing replaces it) [h=32, rank].

Family D, catalogue idea FB1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.57% / -0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.08 | -0.05 | 0.08 | 0.08 | 0.21 | -0.03 | 0.16 | -0.02 | -0.07 | -0.08 | -0.15 | -0.10 | 0.07 | 0.08 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.23 | -2.08% | 2.16% | 17.1% |
| 2 | -0.97 | 0.26 | -1.30% | 1.40% | 11.1% |
| 5 | -0.82 | 0.23 | -0.99% | 1.02% | 8.1% |
| 10 | -0.67 | 0.20 | -0.75% | 0.72% | 5.7% |
| 20 | -0.46 | 0.23 | -0.51% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | 0.03 | -0.01 | -0.04 | 0.01 | -0.03 | -0.04 | -0.01 | 0.00 | 0.01 | -0.01 | -0.00 | 0.05 | 0.05 | 0.10 | 0.03 | 0.03 | 0.03 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.78 | 0.68 | -0.08 |
| 2013 | 0.11 | -0.97 | -1.82 |
| 2014 | -0.07 | 1.34 | 0.61 |
| 2015 | -0.03 | 0.68 | 0.14 |
| 2016 | -0.13 | -0.40 | -1.01 |
| 2017 | 0.09 | -0.08 | -0.86 |
| 2018 | 0.13 | 0.80 | 0.07 |
| 2019 | -0.57 | -0.38 | -1.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.17 | 0.18 |
