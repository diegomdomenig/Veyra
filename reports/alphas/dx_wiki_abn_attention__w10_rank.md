# dx_wiki_abn_attention__w10_rank

Abnormal Wikipedia attention (negative): mean log desktop views over w sessions minus the prior 60-session mean, rank residualised on |w-session return| and the Benzinga article count; no score for 60 sessions after an article change [w=10, rank].

Family D, catalogue idea AT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -2.88 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.23 |
| Sharpe, gross, best half-life | -0.97 |
| **Sharpe, net of 5 bps/side** | **-1.69** |
| Sharpe, net, traded one session later | -1.61 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -2.40% |
| daily turnover | 6.2% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | -0.80% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | -0.01 | -0.05 | -0.02 | 0.12 | -0.23 | -0.04 | -0.17 | -0.20 | 0.13 | 0.09 | 0.05 | 0.06 | -0.08 | 0.15 | -1.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.76 | -1.23 | -4.63% | 2.87% | 22.8% |
| 2 | -2.59 | -1.10 | -3.26% | 1.62% | 12.9% |
| 5 | -2.09 | -0.97 | -2.72% | 1.22% | 9.6% |
| 10 | -1.81 | -0.92 | -2.45% | 0.96% | 7.7% |
| 20 | -1.69 | -0.97 | -2.40% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.24 | -0.22 | -0.18 | -0.14 | -0.12 | -0.11 | -0.08 | -0.05 | -0.07 | -0.09 | -0.09 | -0.10 | -0.08 | -0.08 | -0.08 | -0.11 | -0.16 | -0.15 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.81 | -0.53 | -1.25 |
| 2013 | -0.03 | -0.14 | -0.95 |
| 2014 | 0.25 | 0.11 | -0.68 |
| 2015 | -0.41 | -1.18 | -1.81 |
| 2016 | -0.12 | -1.69 | -2.36 |
| 2017 | -0.40 | -1.38 | -2.14 |
| 2018 | 0.04 | -0.94 | -1.71 |
| 2019 | -0.50 | -1.60 | -2.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.48 | -0.08 |
