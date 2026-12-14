# dx_stealth_restatement__w504_z

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=504, z].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.61** |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.61% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | -0.08% / 2.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.12 | 0.01 | -0.04 | -0.08 | -0.06 | 0.02 | -0.12 | -0.00 | 0.05 | -0.09 | 0.13 | -0.10 | -0.13 | 0.09 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 0.83 | 1.58% | 0.36% | 2.8% |
| 2 | 0.59 | 0.81 | 1.56% | 0.31% | 2.5% |
| 5 | 0.60 | 0.80 | 1.58% | 0.30% | 2.3% |
| 10 | 0.60 | 0.80 | 1.59% | 0.29% | 2.3% |
| 20 | 0.61 | 0.81 | 1.61% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.00 | 0.00 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.05 | 0.06 | 0.05 | 0.04 | 0.04 | 0.04 | 0.03 | 0.01 | 0.01 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | 1.09 | 0.86 |
| 2013 | 0.19 | -1.41 | -1.65 |
| 2014 | -0.03 | 1.50 | 1.29 |
| 2015 | -0.62 | 1.37 | 1.20 |
| 2016 | -0.09 | 2.17 | 2.00 |
| 2017 | 0.17 | 0.10 | -0.13 |
| 2018 | -0.13 | 0.34 | 0.11 |
| 2019 | 0.33 | 0.16 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.07 | -0.08 |
