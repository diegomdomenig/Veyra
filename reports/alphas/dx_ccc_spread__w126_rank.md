# dx_ccc_spread__w126_rank

Short cash conversion cycle: minus 365 x (inventory/COGS + receivables/revenue - payables/COGS) (TTM flows, latest balance sheet), averaged over w sessions; financials (SIC 60-67) excluded [w=126, rank].

Family D, catalogue idea FN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | 0.84% / -0.88% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.01 | -0.04 | 0.02 | 0.02 | 0.02 | -0.04 | -0.03 | -0.03 | 0.01 | 0.05 | 0.00 | 0.14 | -0.07 | 0.04 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | -0.05 | -0.63% | 0.28% | 2.2% |
| 2 | -0.25 | -0.03 | -0.56% | 0.25% | 2.0% |
| 5 | -0.26 | -0.03 | -0.56% | 0.25% | 2.0% |
| 10 | -0.26 | -0.03 | -0.56% | 0.25% | 1.9% |
| 20 | -0.25 | -0.02 | -0.54% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | 0.00 | -0.01 | -0.01 | -0.00 | -0.01 | -0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.03 | -0.04 | -0.03 | -0.02 | -0.04 | -0.03 | -0.03 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -0.77 | -1.02 |
| 2013 | 0.16 | 0.25 | 0.01 |
| 2014 | 0.28 | 0.60 | 0.36 |
| 2015 | 0.21 | -0.36 | -0.57 |
| 2016 | 0.55 | 0.22 | 0.01 |
| 2017 | -0.01 | 1.27 | 1.03 |
| 2018 | -0.30 | -0.26 | -0.48 |
| 2019 | -0.71 | -0.93 | -1.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.32 | 0.12 |
