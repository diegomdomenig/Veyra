# dx_ccc_spread__w252_z

Short cash conversion cycle: minus 365 x (inventory/COGS + receivables/revenue - payables/COGS) (TTM flows, latest balance sheet), averaged over w sessions; financials (SIC 60-67) excluded [w=252, z].

Family D, catalogue idea FN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.31 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 1.69% / -0.85% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.02 | -0.04 | 0.04 | 0.04 | 0.01 | -0.03 | -0.04 | -0.04 | 0.04 | 0.02 | 0.03 | 0.12 | -0.04 | 0.03 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.25 | 0.17% | 0.28% | 2.2% |
| 2 | 0.12 | 0.31 | 0.33% | 0.27% | 2.1% |
| 5 | 0.11 | 0.30 | 0.30% | 0.26% | 2.1% |
| 10 | 0.09 | 0.28 | 0.26% | 0.26% | 2.1% |
| 20 | 0.08 | 0.27 | 0.22% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.04 | -0.05 | -0.04 | -0.05 | -0.05 | -0.06 | -0.06 | -0.08 | -0.08 | -0.09 | -0.08 | -0.09 | -0.09 | -0.09 | -0.10 | -0.11 | -0.10 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | -0.86 | -1.07 |
| 2013 | 0.31 | 0.08 | -0.13 |
| 2014 | 0.35 | 1.14 | 0.92 |
| 2015 | -0.09 | 0.22 | 0.04 |
| 2016 | 0.59 | 0.68 | 0.50 |
| 2017 | -0.21 | 1.69 | 1.50 |
| 2018 | -0.59 | -0.04 | -0.22 |
| 2019 | -0.69 | -0.22 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | -0.52 | 0.02 |
