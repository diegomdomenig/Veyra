# dx_redaction_ct_order__w252_z

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=252, z].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.83 |
| Sharpe, gross, best half-life | -0.81 |
| **Sharpe, net of 5 bps/side** | **-1.00** |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -3.01% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.29% / -2.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.22 | 0.12 | -0.11 | -0.17 | -0.38 | -0.04 | -0.38 | 0.15 | 0.20 | 0.27 | 0.36 | 0.37 | -0.26 | 0.43 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | -0.83 | -3.19% | 0.42% | 3.3% |
| 2 | -1.00 | -0.81 | -3.04% | 0.34% | 2.7% |
| 5 | -1.00 | -0.81 | -3.01% | 0.31% | 2.5% |
| 10 | -1.01 | -0.83 | -3.03% | 0.30% | 2.4% |
| 20 | -1.03 | -0.85 | -3.07% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.10 | -0.09 | -0.08 | -0.08 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.10 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | -0.74 | -1.00 |
| 2013 | -0.31 | -3.39 | -3.63 |
| 2014 | -0.89 | -2.78 | -3.00 |
| 2015 | -0.48 | -1.19 | -1.35 |
| 2016 | 0.14 | 1.06 | 0.92 |
| 2017 | -0.13 | -1.05 | -1.23 |
| 2018 | 0.23 | 0.00 | -0.20 |
| 2019 | 0.43 | -0.10 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.14 | 0.03 |
