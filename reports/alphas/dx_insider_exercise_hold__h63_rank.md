# dx_insider_exercise_hold__h63_rank

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=63, rank].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -1.01 |
| IC t-stat (Newey-West, 10 lags) | -2.88 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 1.28% / -0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.06 | 0.04 | -0.03 | -0.06 | 0.29 | 0.02 | 0.21 | 0.08 | -0.10 | -0.16 | -0.11 | -0.15 | 0.10 | 0.14 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.57 | 0.03% | 0.63% | 5.0% |
| 2 | 0.11 | 0.56 | 0.18% | 0.46% | 3.7% |
| 5 | 0.08 | 0.50 | 0.13% | 0.41% | 3.2% |
| 10 | 0.01 | 0.41 | 0.02% | 0.36% | 2.9% |
| 20 | -0.07 | 0.32 | -0.10% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.50 | -0.49 | -0.48 | -0.48 | -0.48 | -0.52 | -0.51 | -0.52 | -0.51 | -0.51 | -0.50 | -0.50 | -0.52 | -0.52 | -0.54 | -0.51 | -0.53 | -0.51 | -0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | 0.37 | -0.10 |
| 2013 | -1.11 | -0.65 | -1.29 |
| 2014 | -0.51 | 0.57 | 0.01 |
| 2015 | -0.87 | -0.15 | -0.65 |
| 2016 | 0.12 | -0.34 | -0.78 |
| 2017 | -0.22 | 0.67 | 0.22 |
| 2018 | -0.26 | 2.16 | 1.74 |
| 2019 | -0.72 | 1.13 | 0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.55 | -0.34 | -0.57 |
