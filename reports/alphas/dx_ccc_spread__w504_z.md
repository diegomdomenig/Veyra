# dx_ccc_spread__w504_z

Short cash conversion cycle: minus 365 x (inventory/COGS + receivables/revenue - payables/COGS) (TTM flows, latest balance sheet), averaged over w sessions; financials (SIC 60-67) excluded [w=504, z].

Family D, catalogue idea FN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 1.20% / -1.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.02 | -0.06 | 0.01 | 0.04 | -0.02 | -0.00 | -0.01 | -0.04 | 0.03 | 0.01 | -0.01 | 0.12 | -0.03 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | -0.05 | -0.67% | 0.28% | 2.2% |
| 2 | -0.30 | -0.11 | -0.80% | 0.26% | 2.1% |
| 5 | -0.31 | -0.11 | -0.81% | 0.26% | 2.1% |
| 10 | -0.31 | -0.12 | -0.83% | 0.26% | 2.0% |
| 20 | -0.32 | -0.13 | -0.84% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.06 | -0.08 | -0.08 | -0.09 | -0.08 | -0.08 | -0.08 | -0.08 | -0.09 | -0.09 | -0.09 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | -1.79 | -2.01 |
| 2013 | 0.08 | 0.12 | -0.13 |
| 2014 | 0.55 | 1.61 | 1.38 |
| 2015 | -0.06 | 0.71 | 0.52 |
| 2016 | 0.52 | 0.75 | 0.55 |
| 2017 | -0.15 | 1.43 | 1.24 |
| 2018 | -0.37 | -1.00 | -1.19 |
| 2019 | -0.91 | -1.34 | -1.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.52 | 0.03 |
