# dx_redaction_ct_order__w504_z

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=504, z].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.85 |
| Sharpe, gross, best half-life | -0.84 |
| **Sharpe, net of 5 bps/side** | **-1.02** |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -3.12% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.27% / -2.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.23 | 0.13 | -0.12 | -0.19 | -0.39 | -0.04 | -0.39 | 0.15 | 0.19 | 0.27 | 0.37 | 0.37 | -0.28 | 0.45 | -1.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | -0.85 | -3.22% | 0.37% | 2.9% |
| 2 | -1.02 | -0.84 | -3.12% | 0.30% | 2.4% |
| 5 | -1.03 | -0.85 | -3.12% | 0.29% | 2.3% |
| 10 | -1.04 | -0.87 | -3.14% | 0.28% | 2.2% |
| 20 | -1.07 | -0.90 | -3.20% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.13 | -0.13 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.12 | -0.13 | -0.12 | -0.12 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | -0.77 | -1.01 |
| 2013 | -0.23 | -3.06 | -3.30 |
| 2014 | -0.87 | -2.81 | -3.03 |
| 2015 | -0.77 | -1.22 | -1.38 |
| 2016 | 0.40 | 1.17 | 1.04 |
| 2017 | -0.19 | -1.30 | -1.47 |
| 2018 | 0.16 | -0.02 | -0.21 |
| 2019 | 0.31 | -0.53 | -0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.12 | -0.08 |
