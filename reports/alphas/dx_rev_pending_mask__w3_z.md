# dx_rev_pending_mask__w3_z

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a pending event taken out of the book: an earnings release expected within w sessions, a merger/tender/going-private filing in the last 126 sessions, or a filtered insider purchase in the last 3 (catalogue section 4, interaction 11) [w=3, z].

Family D, catalogue idea NWx4.11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 3.23 |
| IC t-stat (Newey-West, 10 lags) | 6.79 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.53 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 22.9% |
| cost-model cost a year | 4.21% |
| long leg / short leg excess return a year | 1.35% / 0.47% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.27 | -0.01 | -0.09 | -0.04 | 0.06 | -0.51 | -0.42 | -0.20 | -0.12 | 0.16 | 0.29 | 0.17 | 0.25 | -0.10 | 0.51 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.20 | 1.53 | -15.62% | 18.29% | 145.2% |
| 2 | -3.06 | 1.43 | -5.78% | 8.23% | 65.3% |
| 5 | -1.62 | 1.37 | -3.10% | 5.48% | 43.5% |
| 10 | -0.94 | 1.16 | -1.89% | 3.97% | 31.5% |
| 20 | -0.61 | 0.82 | -1.33% | 2.88% | 22.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.11 | 0.01 | 0.09 | -0.16 | 0.05 | 0.11 | 0.07 | 0.15 | 0.07 | -0.01 | 0.09 | -0.01 | -0.04 | -0.17 | -0.02 | 0.13 | 0.21 | -0.01 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 2.86 | 1.34 |
| 2013 | 1.25 | 2.03 | 0.09 |
| 2014 | 1.42 | -0.45 | -1.89 |
| 2015 | 1.25 | -0.97 | -2.19 |
| 2016 | 0.55 | 2.56 | 1.05 |
| 2017 | 0.79 | 0.50 | -1.05 |
| 2018 | 0.90 | -0.34 | -1.58 |
| 2019 | 1.21 | 1.12 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.87 | 1.33 |
