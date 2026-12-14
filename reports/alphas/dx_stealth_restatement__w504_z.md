# dx_stealth_restatement__w504_z

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=504, z].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.75 |
| **Sharpe, net of 5 bps/side** | **0.53** |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 1.20% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.12% / 1.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.11 | 0.01 | -0.04 | -0.08 | -0.06 | 0.01 | -0.12 | 0.00 | 0.05 | -0.09 | 0.12 | -0.10 | -0.15 | 0.09 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.77 | 1.18% | 0.35% | 2.8% |
| 2 | 0.49 | 0.73 | 1.14% | 0.30% | 2.4% |
| 5 | 0.50 | 0.73 | 1.16% | 0.29% | 2.3% |
| 10 | 0.51 | 0.74 | 1.18% | 0.28% | 2.2% |
| 20 | 0.53 | 0.75 | 1.20% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.11 | 0.11 | 0.13 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.14 | 0.15 | 0.14 | 0.12 | 0.13 | 0.13 | 0.12 | 0.10 | 0.10 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | 1.15 | 0.89 |
| 2013 | 0.25 | -1.95 | -2.21 |
| 2014 | 0.03 | 1.64 | 1.42 |
| 2015 | -0.55 | 1.09 | 0.89 |
| 2016 | 0.04 | 2.22 | 2.02 |
| 2017 | 0.43 | 0.20 | -0.05 |
| 2018 | -0.03 | 0.44 | 0.20 |
| 2019 | 0.39 | 0.22 | -0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.20 | 0.09 |
