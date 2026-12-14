# dx_wiki_abn_attention__w3_rank

Abnormal Wikipedia attention (negative): mean log desktop views over w sessions minus the prior 60-session mean, rank residualised on |w-session return| and the Benzinga article count; no score for 60 sessions after an article change [w=3, rank].

Family D, catalogue idea AT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.18 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.03 |
| Sharpe, gross, best half-life | -1.19 |
| **Sharpe, net of 5 bps/side** | **-2.12** |
| Sharpe, net, traded one session later | -2.05 |
| Sharpe, net of the cost model ($100M) | -2.30 |
| annual return, net of 5 bps | -3.09% |
| daily turnover | 8.8% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year | -0.99% / -0.76% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.00 | -0.02 | -0.03 | -0.01 | 0.11 | -0.20 | -0.04 | -0.16 | -0.19 | 0.14 | 0.08 | 0.05 | 0.07 | -0.08 | 0.13 | -2.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.84 | -1.03 | -8.15% | 6.69% | 53.1% |
| 2 | -4.03 | -1.24 | -5.20% | 3.35% | 26.6% |
| 5 | -2.95 | -1.21 | -3.96% | 2.10% | 16.7% |
| 10 | -2.40 | -1.16 | -3.34% | 1.49% | 11.8% |
| 20 | -2.12 | -1.19 | -3.09% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.20 | -0.24 | -0.17 | -0.13 | -0.09 | -0.15 | -0.21 | -0.14 | -0.06 | -0.03 | -0.02 | -0.07 | -0.10 | -0.03 | 0.02 | -0.01 | -0.11 | -0.16 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | -1.20 | -2.14 |
| 2013 | 0.08 | -0.54 | -1.56 |
| 2014 | 0.16 | -0.00 | -0.99 |
| 2015 | -0.37 | -2.02 | -2.84 |
| 2016 | 0.07 | -1.46 | -2.31 |
| 2017 | -0.47 | -1.78 | -2.77 |
| 2018 | 0.07 | -0.56 | -1.54 |
| 2019 | -0.49 | -1.71 | -2.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.29 | 0.02 |
