# dx_stealth_restatement__w126_z

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=126, z].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0039 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.05% / 0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.09 | -0.04 | -0.03 | -0.02 | -0.17 | -0.02 | -0.15 | 0.02 | 0.08 | 0.04 | 0.15 | -0.01 | -0.12 | 0.08 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.10 | -0.51% | 0.57% | 4.5% |
| 2 | -0.12 | 0.11 | -0.35% | 0.43% | 3.4% |
| 5 | -0.07 | 0.14 | -0.21% | 0.38% | 3.0% |
| 10 | -0.05 | 0.15 | -0.15% | 0.35% | 2.8% |
| 20 | -0.04 | 0.16 | -0.11% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.06 | -0.06 | -0.04 | -0.05 | -0.06 | -0.07 | -0.06 | -0.01 | -0.03 | -0.03 | -0.01 | -0.03 | -0.07 | -0.04 | -0.06 | -0.06 | -0.09 | -0.11 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.47 | 1.33 | 1.14 |
| 2013 | -0.36 | -1.11 | -1.33 |
| 2014 | 0.07 | -0.74 | -0.95 |
| 2015 | -0.56 | 0.59 | 0.45 |
| 2016 | 0.01 | 1.10 | 0.91 |
| 2017 | -0.01 | -0.07 | -0.30 |
| 2018 | 0.32 | -0.13 | -0.35 |
| 2019 | 0.30 | -0.48 | -0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.03 | -0.16 |
