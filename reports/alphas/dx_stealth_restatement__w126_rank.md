# dx_stealth_restatement__w126_rank

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=126, rank].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.33% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.02 | -0.03 | -0.00 | -0.01 | -0.07 | -0.04 | -0.04 | -0.02 | 0.02 | -0.05 | 0.09 | -0.12 | -0.07 | 0.04 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.20 | -0.30% | 0.42% | 3.3% |
| 2 | -0.07 | 0.26 | -0.12% | 0.35% | 2.7% |
| 5 | 0.04 | 0.36 | 0.08% | 0.32% | 2.5% |
| 10 | 0.11 | 0.42 | 0.19% | 0.30% | 2.4% |
| 20 | 0.13 | 0.43 | 0.24% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.29 | 0.31 | 0.32 | 0.31 | 0.33 | 0.31 | 0.33 | 0.33 | 0.35 | 0.36 | 0.35 | 0.33 | 0.34 | 0.36 | 0.35 | 0.34 | 0.31 | 0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 1.75 | 1.48 |
| 2013 | -0.43 | -0.45 | -0.77 |
| 2014 | 0.65 | -1.11 | -1.44 |
| 2015 | 0.06 | 0.79 | 0.54 |
| 2016 | -0.01 | 1.34 | 1.06 |
| 2017 | 0.87 | 1.69 | 1.34 |
| 2018 | 0.37 | 0.16 | -0.18 |
| 2019 | 0.39 | -1.28 | -1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.46 | 0.27 |
