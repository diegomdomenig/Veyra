# dx_recall_cluster__w126_z

Recall cluster: minus FDA Class I (3) and Class II (1) recalls over w sessions per $bn of TTM revenue, firms with a recall in the last 3 years [w=126, z].

Family D, catalogue idea HC8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.61** |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 4.16% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 3.06% / 1.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.06 | 0.09 | 0.02 | -0.02 | 0.07 | 0.00 | -0.01 | 0.04 | 0.02 | -0.01 | 0.03 | 0.01 | -0.01 | 0.02 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.64 | 4.12% | 0.65% | 5.2% |
| 2 | 0.58 | 0.68 | 4.07% | 0.48% | 3.8% |
| 5 | 0.60 | 0.69 | 4.18% | 0.42% | 3.4% |
| 10 | 0.61 | 0.70 | 4.16% | 0.40% | 3.1% |
| 20 | 0.61 | 0.70 | 3.91% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.41 | 0.43 | 0.39 | 0.43 | 0.45 | 0.45 | 0.46 | 0.43 | 0.44 | 0.45 | 0.46 | 0.39 | 0.30 | 0.25 | 0.22 | 0.25 | 0.24 | 0.15 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 1.20 | 1.07 |
| 2013 | 0.26 | 0.96 | 0.83 |
| 2014 | 0.18 | -0.58 | -0.69 |
| 2015 | 1.70 | 0.99 | 0.89 |
| 2016 | -0.04 | -0.14 | -0.27 |
| 2017 | -0.35 | -0.75 | -0.91 |
| 2018 | 0.20 | 2.11 | 2.01 |
| 2019 | 1.15 | 1.19 | 1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
