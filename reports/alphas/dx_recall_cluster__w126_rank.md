# dx_recall_cluster__w126_rank

Recall cluster: minus FDA Class I (3) and Class II (1) recalls over w sessions per $bn of TTM revenue, firms with a recall in the last 3 years [w=126, rank].

Family D, catalogue idea HC8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **0.66** |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 2.60% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 1.76% / 1.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.04 | 0.09 | 0.03 | -0.09 | 0.08 | 0.02 | 0.02 | 0.05 | 0.03 | -0.09 | 0.00 | -0.03 | 0.01 | 0.03 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.78 | 2.40% | 0.57% | 4.5% |
| 2 | 0.66 | 0.82 | 2.60% | 0.42% | 3.4% |
| 5 | 0.65 | 0.81 | 2.58% | 0.38% | 3.0% |
| 10 | 0.64 | 0.79 | 2.55% | 0.35% | 2.8% |
| 20 | 0.65 | 0.79 | 2.58% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | -0.02 | 0.01 | 0.03 | -0.01 | 0.02 | 0.03 | 0.01 | 0.01 | -0.03 | -0.05 | -0.04 | -0.13 | -0.13 | -0.12 | -0.15 | -0.23 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 0.67 | 0.48 |
| 2013 | -0.33 | 0.19 | 0.00 |
| 2014 | 0.41 | -0.73 | -0.95 |
| 2015 | 1.23 | 1.91 | 1.75 |
| 2016 | 0.01 | 0.42 | 0.27 |
| 2017 | -1.84 | -0.94 | -1.13 |
| 2018 | 0.54 | 2.31 | 2.17 |
| 2019 | 0.13 | 1.84 | 1.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
