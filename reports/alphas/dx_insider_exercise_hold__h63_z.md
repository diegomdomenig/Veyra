# dx_insider_exercise_hold__h63_z

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=63, z].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -2.82 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 1.35% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.04 | 0.04 | -0.03 | -0.04 | 0.26 | 0.02 | 0.18 | 0.03 | -0.09 | -0.13 | -0.08 | -0.10 | 0.05 | 0.10 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.49 | -0.02% | 0.81% | 6.4% |
| 2 | 0.15 | 0.54 | 0.32% | 0.56% | 4.4% |
| 5 | 0.18 | 0.53 | 0.36% | 0.47% | 3.7% |
| 10 | 0.17 | 0.50 | 0.33% | 0.41% | 3.3% |
| 20 | 0.15 | 0.48 | 0.29% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.45 | -0.43 | -0.41 | -0.43 | -0.41 | -0.41 | -0.44 | -0.44 | -0.43 | -0.39 | -0.40 | -0.38 | -0.38 | -0.38 | -0.39 | -0.35 | -0.33 | -0.35 | -0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.11 | -0.05 | -0.38 |
| 2013 | -0.93 | -0.34 | -0.77 |
| 2014 | -0.37 | 0.60 | 0.16 |
| 2015 | -0.73 | 0.10 | -0.25 |
| 2016 | 0.07 | -0.03 | -0.36 |
| 2017 | -0.53 | 0.21 | -0.15 |
| 2018 | -0.43 | 1.76 | 1.42 |
| 2019 | -0.60 | 1.80 | 1.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.43 | -0.49 |
