# dx_pr_template_break__h32_rank

Release template break: the EX-99's cosine similarity to the previous release, z-scored against the firm's previous 8 (low = the release changed shape = sell); held h sessions [h=32, rank].

Family D, catalogue idea TX8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | -0.40 |
| **Sharpe, net of 5 bps/side** | **-0.93** |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.20% / -0.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.04 | -0.01 | 0.02 | 0.00 | 0.10 | 0.06 | 0.08 | 0.01 | -0.05 | -0.04 | -0.11 | -0.06 | 0.03 | 0.03 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.30 | -2.16% | 2.51% | 19.9% |
| 2 | -0.99 | -0.30 | -1.10% | 0.51% | 4.1% |
| 5 | -0.97 | -0.36 | -1.09% | 0.44% | 3.5% |
| 10 | -0.95 | -0.38 | -1.08% | 0.40% | 3.2% |
| 20 | -0.93 | -0.40 | -1.08% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.08 | 0.02 | 0.05 | 0.06 | 0.04 | 0.09 | 0.06 | 0.06 | 0.09 | 0.09 | 0.06 | 0.16 | 0.09 | 0.15 | 0.14 | 0.22 | 0.19 | 0.14 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | -3.48 | -3.98 |
| 2013 | 0.37 | 0.27 | -0.29 |
| 2014 | 0.07 | -0.89 | -1.48 |
| 2015 | 0.13 | 0.60 | 0.07 |
| 2016 | -0.37 | 0.33 | -0.19 |
| 2017 | 0.55 | -0.51 | -1.08 |
| 2018 | 0.05 | -0.23 | -0.76 |
| 2019 | 0.40 | 0.60 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.01 | 0.29 |
