# dx_redaction_ct_order__w504_z

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=504, z].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.35 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.86 |
| Sharpe, gross, best half-life | -0.85 |
| **Sharpe, net of 5 bps/side** | **-1.03** |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -3.21% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.27% / -2.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.23 | 0.13 | -0.12 | -0.19 | -0.38 | -0.04 | -0.38 | 0.15 | 0.19 | 0.27 | 0.37 | 0.36 | -0.28 | 0.44 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.86 | -3.31% | 0.37% | 2.9% |
| 2 | -1.03 | -0.85 | -3.21% | 0.31% | 2.4% |
| 5 | -1.04 | -0.86 | -3.20% | 0.29% | 2.3% |
| 10 | -1.05 | -0.88 | -3.23% | 0.28% | 2.2% |
| 20 | -1.08 | -0.91 | -3.29% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.13 | -0.14 | -0.14 | -0.13 | -0.13 | -0.12 | -0.11 | -0.12 | -0.13 | -0.13 | -0.12 | -0.13 | -0.13 | -0.13 | -0.14 | -0.13 | -0.14 | -0.13 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -0.74 | -0.98 |
| 2013 | -0.24 | -3.16 | -3.39 |
| 2014 | -0.85 | -2.86 | -3.08 |
| 2015 | -0.77 | -1.22 | -1.38 |
| 2016 | 0.40 | 1.19 | 1.06 |
| 2017 | -0.21 | -1.22 | -1.39 |
| 2018 | 0.13 | -0.04 | -0.24 |
| 2019 | 0.30 | -0.59 | -0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.13 | -0.10 |
