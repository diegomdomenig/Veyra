# dx_filing_lag_chg__h126_rank

Minus the reporting lag of the latest 10-K/10-Q (acceptance - period end) against the firm's previous 8 lags of the same form, in units of their std (floor 2 days), from acceptance, held h sessions (a newer filing replaces it) [h=126, rank].

Family D, catalogue idea FB1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.55% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.10 | -0.08 | 0.07 | 0.11 | 0.25 | -0.03 | 0.21 | -0.03 | -0.09 | -0.12 | -0.18 | -0.14 | 0.14 | 0.12 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.03 | -0.75% | 0.54% | 4.3% |
| 2 | -0.56 | 0.04 | -0.64% | 0.44% | 3.5% |
| 5 | -0.48 | 0.09 | -0.55% | 0.40% | 3.2% |
| 10 | -0.38 | 0.16 | -0.44% | 0.37% | 3.0% |
| 20 | -0.19 | 0.31 | -0.22% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.16 | 0.17 | 0.16 | 0.16 | 0.17 | 0.16 | 0.17 | 0.16 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.17 | 0.17 | 0.17 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 1.42 | 0.88 |
| 2013 | 0.16 | -0.14 | -0.77 |
| 2014 | 0.23 | 0.51 | -0.01 |
| 2015 | 0.27 | 0.36 | -0.03 |
| 2016 | 0.11 | -0.45 | -0.89 |
| 2017 | 0.06 | 0.59 | -0.01 |
| 2018 | 0.15 | 0.84 | 0.28 |
| 2019 | -0.08 | -0.35 | -0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.19 | 0.32 |
