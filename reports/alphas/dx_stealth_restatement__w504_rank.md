# dx_stealth_restatement__w504_rank

Quiet revisions of prior-period net income and equity in later 10-K/10-Qs (largest revision per item and filing over assets; downward revisions counted 1.25x, upward -0.25x), summed over filings known in the last w sessions (negative = revised) [w=504, rank].

Family D, catalogue idea FB4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **0.44** |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.37% / 0.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.03 | 0.00 | -0.01 | -0.06 | 0.07 | 0.02 | 0.04 | -0.04 | 0.01 | -0.18 | 0.02 | -0.22 | -0.06 | 0.08 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.82 | 0.60% | 0.27% | 2.2% |
| 2 | 0.42 | 0.78 | 0.57% | 0.25% | 2.0% |
| 5 | 0.41 | 0.77 | 0.57% | 0.24% | 1.9% |
| 10 | 0.41 | 0.76 | 0.56% | 0.24% | 1.9% |
| 20 | 0.41 | 0.77 | 0.57% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.35 | 0.37 | 0.38 | 0.38 | 0.36 | 0.37 | 0.36 | 0.37 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 | 0.35 | 0.33 | 0.33 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 2.05 | 1.70 |
| 2013 | -0.03 | -1.44 | -1.83 |
| 2014 | 0.64 | 1.68 | 1.30 |
| 2015 | -0.18 | 0.65 | 0.30 |
| 2016 | 0.70 | 2.00 | 1.64 |
| 2017 | 0.91 | 1.51 | 1.07 |
| 2018 | 0.05 | 0.30 | -0.11 |
| 2019 | 0.29 | -0.58 | -1.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.56 | 0.34 |
