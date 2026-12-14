# dx_insider_exercise_hold__h252_rank

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=252, rank].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.49 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.97% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.04 | 0.02 | 0.00 | -0.07 | 0.27 | -0.01 | 0.27 | 0.04 | -0.08 | -0.21 | -0.10 | -0.16 | 0.11 | 0.16 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.40 | -0.06% | 0.29% | 2.3% |
| 2 | -0.02 | 0.40 | -0.02% | 0.25% | 2.0% |
| 5 | -0.03 | 0.37 | -0.04% | 0.24% | 1.9% |
| 10 | -0.05 | 0.34 | -0.06% | 0.23% | 1.8% |
| 20 | -0.07 | 0.32 | -0.09% | 0.22% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.25 | -0.24 | -0.24 | -0.23 | -0.24 | -0.24 | -0.23 | -0.23 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 | -0.24 | -0.25 | -0.26 | -0.25 | -0.24 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | 0.51 | 0.10 |
| 2013 | -0.67 | -0.81 | -1.27 |
| 2014 | -0.17 | 0.04 | -0.48 |
| 2015 | -0.45 | 1.00 | 0.58 |
| 2016 | 0.10 | 0.06 | -0.35 |
| 2017 | -0.48 | 0.25 | -0.17 |
| 2018 | -0.04 | 1.18 | 0.81 |
| 2019 | -0.33 | 0.59 | 0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.24 | -0.35 |
