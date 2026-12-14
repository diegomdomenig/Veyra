# dx_stealth_restatement__w252_z

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=252, z].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.16** |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | 0.27% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | -0.10 | -0.03 | -0.01 | -0.05 | -0.17 | -0.02 | -0.12 | -0.01 | 0.08 | -0.00 | 0.14 | -0.06 | -0.12 | 0.08 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.44 | 0.39% | 0.41% | 3.2% |
| 2 | 0.15 | 0.39 | 0.35% | 0.33% | 2.6% |
| 5 | 0.15 | 0.39 | 0.37% | 0.31% | 2.5% |
| 10 | 0.15 | 0.38 | 0.35% | 0.30% | 2.4% |
| 20 | 0.11 | 0.34 | 0.25% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.10 | 0.10 | 0.09 | 0.11 | 0.09 | 0.07 | 0.08 | 0.07 | 0.08 | 0.06 | 0.05 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | 1.45 | 1.16 |
| 2013 | 0.03 | -1.64 | -1.96 |
| 2014 | 0.05 | 0.22 | -0.10 |
| 2015 | -0.07 | 0.25 | 0.02 |
| 2016 | -0.22 | 1.80 | 1.56 |
| 2017 | 0.42 | 0.67 | 0.36 |
| 2018 | 0.12 | 0.84 | 0.53 |
| 2019 | 0.36 | -0.65 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.17 | 0.03 |
