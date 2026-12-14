# dx_insider_exercise_hold

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=126, rank].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.71 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.87% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.05 | 0.03 | -0.03 | -0.08 | 0.33 | -0.01 | 0.23 | 0.07 | -0.09 | -0.18 | -0.11 | -0.15 | 0.10 | 0.18 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.32 | -0.21% | 0.40% | 3.2% |
| 2 | -0.11 | 0.30 | -0.15% | 0.32% | 2.5% |
| 5 | -0.14 | 0.25 | -0.20% | 0.29% | 2.3% |
| 10 | -0.16 | 0.22 | -0.22% | 0.27% | 2.2% |
| 20 | -0.16 | 0.21 | -0.22% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.39 | -0.37 | -0.37 | -0.37 | -0.37 | -0.40 | -0.40 | -0.41 | -0.39 | -0.38 | -0.37 | -0.37 | -0.40 | -0.39 | -0.40 | -0.39 | -0.40 | -0.39 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | 1.23 | 0.80 |
| 2013 | -0.85 | -0.73 | -1.24 |
| 2014 | -0.22 | -0.08 | -0.57 |
| 2015 | -0.80 | -0.34 | -0.77 |
| 2016 | 0.10 | 0.18 | -0.22 |
| 2017 | -0.21 | 0.30 | -0.12 |
| 2018 | -0.29 | 0.99 | 0.61 |
| 2019 | -0.55 | 0.47 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.30 | -0.49 |
