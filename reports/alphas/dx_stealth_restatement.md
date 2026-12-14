# dx_stealth_restatement

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=252, rank].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.10% / 0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.04 | -0.03 | -0.01 | -0.03 | -0.03 | 0.01 | -0.01 | -0.03 | 0.03 | -0.12 | 0.07 | -0.17 | -0.06 | 0.06 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.33 | -0.05% | 0.32% | 2.6% |
| 2 | -0.01 | 0.32 | -0.02% | 0.28% | 2.2% |
| 5 | 0.01 | 0.34 | 0.02% | 0.27% | 2.1% |
| 10 | 0.03 | 0.35 | 0.04% | 0.26% | 2.1% |
| 20 | 0.04 | 0.36 | 0.07% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.25 | 0.24 | 0.26 | 0.25 | 0.27 | 0.26 | 0.26 | 0.27 | 0.28 | 0.28 | 0.30 | 0.27 | 0.26 | 0.27 | 0.26 | 0.27 | 0.25 | 0.24 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 1.64 | 1.35 |
| 2013 | -0.20 | -0.86 | -1.20 |
| 2014 | 0.43 | 0.65 | 0.28 |
| 2015 | -0.25 | 0.51 | 0.25 |
| 2016 | 0.27 | 1.10 | 0.82 |
| 2017 | 1.02 | 1.58 | 1.20 |
| 2018 | -0.06 | -0.34 | -0.69 |
| 2019 | 0.35 | -1.86 | -2.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.47 | 0.26 |
