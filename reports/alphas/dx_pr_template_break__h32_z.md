# dx_pr_template_break__h32_z

Release template break: the EX-99's cosine similarity to the previous release, z-scored against the firm's previous 8 (low = the release changed shape = sell); held h sessions [h=32, z].

Family D, catalogue idea TX8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 21.4% |
| cost-model cost a year | 6.83% |
| long leg / short leg excess return a year | 2.68% / -0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.01 | -0.02 | 0.02 | -0.01 | 0.07 | 0.02 | 0.05 | -0.02 | -0.05 | -0.01 | -0.06 | -0.02 | 0.01 | 0.01 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.50 | -0.56% | 2.70% | 21.4% |
| 2 | -0.96 | -0.31 | -1.29% | 0.62% | 4.9% |
| 5 | -0.94 | -0.38 | -1.28% | 0.51% | 4.0% |
| 10 | -0.88 | -0.36 | -1.17% | 0.44% | 3.5% |
| 20 | -0.82 | -0.34 | -1.08% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.07 | -0.04 | 0.02 | -0.03 | -0.02 | 0.03 | 0.00 | 0.04 | 0.04 | 0.03 | -0.00 | 0.13 | 0.08 | 0.10 | 0.03 | 0.08 | 0.08 | 0.04 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | 0.40 | -0.69 |
| 2013 | 0.01 | 0.66 | -0.79 |
| 2014 | 0.39 | 1.70 | 0.39 |
| 2015 | 0.42 | 1.06 | 0.80 |
| 2016 | -0.40 | 0.31 | -0.75 |
| 2017 | 0.51 | 0.55 | -0.78 |
| 2018 | -0.18 | 0.10 | -1.02 |
| 2019 | 0.40 | -0.76 | -1.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | -0.13 | 0.37 |
