# dx_stealth_restatement__w126_z

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=126, z].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.08** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.31% / 0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.07 | -0.04 | -0.02 | -0.00 | -0.15 | -0.05 | -0.12 | -0.01 | 0.07 | 0.02 | 0.12 | -0.05 | -0.11 | 0.07 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.10 | -0.53% | 0.52% | 4.1% |
| 2 | -0.16 | 0.11 | -0.37% | 0.40% | 3.2% |
| 5 | -0.11 | 0.15 | -0.26% | 0.36% | 2.8% |
| 10 | -0.09 | 0.15 | -0.21% | 0.33% | 2.7% |
| 20 | -0.08 | 0.16 | -0.19% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.16 | 0.20 | 0.19 | 0.20 | 0.21 | 0.21 | 0.24 | 0.24 | 0.25 | 0.26 | 0.23 | 0.20 | 0.24 | 0.25 | 0.24 | 0.22 | 0.20 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.21 | 1.29 | 1.06 |
| 2013 | -0.33 | -1.62 | -1.88 |
| 2014 | 0.29 | -1.38 | -1.63 |
| 2015 | -0.07 | 0.62 | 0.41 |
| 2016 | -0.10 | 1.30 | 1.05 |
| 2017 | 0.68 | 1.00 | 0.72 |
| 2018 | 0.53 | 0.29 | 0.06 |
| 2019 | 0.32 | -0.58 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.29 | 0.11 |
