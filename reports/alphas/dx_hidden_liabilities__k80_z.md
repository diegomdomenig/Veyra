# dx_hidden_liabilities__k80_z

Hidden liabilities: minus (pension liability + k% of undiscounted operating-lease commitments) / market cap (ASC 842 switches the lease table in 2019) [k=80, z].

Family D, catalogue idea FN15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.29% / 0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.20 | -0.01 | 0.02 | 0.12 | 0.50 | 0.02 | 0.44 | -0.01 | -0.29 | -0.35 | -0.29 | -0.45 | 0.26 | 0.56 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.27 | 0.14% | 0.42% | 3.3% |
| 2 | 0.11 | 0.30 | 0.32% | 0.31% | 2.5% |
| 5 | 0.12 | 0.30 | 0.37% | 0.29% | 2.3% |
| 10 | 0.14 | 0.32 | 0.42% | 0.27% | 2.2% |
| 20 | 0.17 | 0.35 | 0.49% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.12 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | -1.06 | -1.28 |
| 2013 | -0.15 | 0.28 | 0.06 |
| 2014 | 0.01 | -0.33 | -0.54 |
| 2015 | 0.69 | 2.45 | 2.26 |
| 2016 | 0.00 | -1.24 | -1.39 |
| 2017 | 0.26 | 1.42 | 1.26 |
| 2018 | 0.19 | 0.30 | 0.12 |
| 2019 | 0.45 | 0.82 | 0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.17 | 0.20 |
