# dx_wiki_abn_attention

Abnormal Wikipedia attention (negative): mean log desktop views over w sessions minus the prior 60-session mean, rank residualised on |w-session return| and the Benzinga article count; no score for 60 sessions after an article change [w=5, rank].

Family D, catalogue idea AT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.93 |
| IC t-stat (Newey-West, 10 lags) | -2.41 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.11 |
| Sharpe, gross, best half-life | -1.12 |
| **Sharpe, net of 5 bps/side** | **-1.94** |
| Sharpe, net, traded one session later | -1.88 |
| Sharpe, net of the cost model ($100M) | -2.08 |
| annual return, net of 5 bps | -2.80% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | -0.93% / -0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.02 | -0.03 | -0.02 | 0.12 | -0.21 | -0.04 | -0.16 | -0.19 | 0.14 | 0.08 | 0.05 | 0.06 | -0.08 | 0.13 | -2.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.95 | -1.11 | -6.08% | 4.47% | 35.5% |
| 2 | -3.25 | -1.16 | -4.16% | 2.43% | 19.3% |
| 5 | -2.55 | -1.12 | -3.38% | 1.65% | 13.1% |
| 10 | -2.14 | -1.08 | -2.95% | 1.23% | 9.7% |
| 20 | -1.94 | -1.12 | -2.80% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.20 | -0.22 | -0.16 | -0.19 | -0.21 | -0.19 | -0.13 | -0.09 | -0.06 | -0.07 | -0.04 | -0.03 | -0.05 | -0.09 | -0.09 | -0.09 | -0.12 | -0.11 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.66 | -0.84 | -1.68 |
| 2013 | 0.20 | -0.28 | -1.21 |
| 2014 | 0.19 | -0.01 | -0.90 |
| 2015 | -0.38 | -1.65 | -2.37 |
| 2016 | -0.19 | -1.60 | -2.35 |
| 2017 | -0.58 | -1.60 | -2.47 |
| 2018 | 0.15 | -0.77 | -1.65 |
| 2019 | -0.43 | -1.81 | -2.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.37 | 0.13 |
