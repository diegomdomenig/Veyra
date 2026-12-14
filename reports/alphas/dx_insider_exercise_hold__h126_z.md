# dx_insider_exercise_hold__h126_z

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=126, z].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.77% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.06 | 0.04 | -0.05 | -0.06 | 0.28 | -0.03 | 0.19 | 0.05 | -0.08 | -0.12 | -0.06 | -0.10 | 0.05 | 0.12 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.35 | -0.13% | 0.56% | 4.4% |
| 2 | 0.01 | 0.34 | 0.01% | 0.40% | 3.2% |
| 5 | -0.01 | 0.30 | -0.02% | 0.35% | 2.8% |
| 10 | -0.01 | 0.29 | -0.02% | 0.32% | 2.5% |
| 20 | 0.02 | 0.32 | 0.04% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.30 | -0.25 | -0.25 | -0.22 | -0.22 | -0.23 | -0.24 | -0.24 | -0.22 | -0.21 | -0.22 | -0.21 | -0.22 | -0.19 | -0.20 | -0.17 | -0.16 | -0.17 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.12 | 0.47 | 0.15 |
| 2013 | -0.61 | 0.05 | -0.28 |
| 2014 | 0.06 | -0.79 | -1.15 |
| 2015 | -0.63 | 0.23 | -0.03 |
| 2016 | -0.13 | 0.26 | -0.04 |
| 2017 | -0.41 | -0.11 | -0.44 |
| 2018 | -0.26 | 0.84 | 0.59 |
| 2019 | -0.48 | 1.12 | 0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.35 | -0.40 |
