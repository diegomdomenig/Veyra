# dx_hidden_liabilities__k160_z

Hidden liabilities: minus (pension liability + k% of undiscounted operating-lease commitments) / market cap (ASC 842 switches the lease table in 2019) [k=160, z].

Family D, catalogue idea FN15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.38% / 0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.18 | 0.00 | 0.02 | 0.09 | 0.50 | 0.02 | 0.44 | -0.00 | -0.27 | -0.33 | -0.29 | -0.42 | 0.25 | 0.53 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.36 | 0.41% | 0.42% | 3.4% |
| 2 | 0.20 | 0.39 | 0.59% | 0.32% | 2.5% |
| 5 | 0.21 | 0.40 | 0.64% | 0.29% | 2.3% |
| 10 | 0.23 | 0.41 | 0.68% | 0.28% | 2.2% |
| 20 | 0.25 | 0.43 | 0.74% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.12 | 0.13 | 0.11 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.14 | 0.13 | 0.13 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.32 | -0.71 | -0.92 |
| 2013 | -0.15 | 0.48 | 0.26 |
| 2014 | -0.14 | -0.41 | -0.62 |
| 2015 | 0.70 | 2.64 | 2.45 |
| 2016 | 0.06 | -1.19 | -1.35 |
| 2017 | 0.26 | 1.55 | 1.39 |
| 2018 | 0.15 | 0.22 | 0.04 |
| 2019 | 0.43 | 0.77 | 0.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.19 |
