# dx_rev_pending_mask__w3_rank

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a pending event taken out of the book: an earnings release expected within w sessions, a merger/tender/going-private filing in the last 126 sessions, or a filtered insider purchase in the last 3 (catalogue section 4, interaction 11) [w=3, rank].

Family D, catalogue idea NWx4.11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0096 |
| IC information ratio, annualised | 3.13 |
| IC t-stat (Newey-West, 10 lags) | 6.54 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.64 |
| Sharpe, gross, best half-life | 1.04 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 25.1% |
| cost-model cost a year | 4.57% |
| long leg / short leg excess return a year | 1.57% / 0.67% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 77% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.27 | -0.01 | -0.09 | -0.04 | 0.07 | -0.50 | -0.40 | -0.21 | -0.12 | 0.15 | 0.29 | 0.16 | 0.26 | -0.10 | 0.48 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.06 | 1.64 | -14.73% | 17.16% | 136.2% |
| 2 | -3.35 | 1.69 | -5.92% | 8.65% | 68.7% |
| 5 | -1.72 | 1.65 | -3.15% | 5.92% | 47.0% |
| 10 | -0.94 | 1.43 | -1.82% | 4.33% | 34.4% |
| 20 | -0.55 | 1.04 | -1.18% | 3.16% | 25.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.96 | 0.11 | 0.03 | 0.08 | -0.15 | 0.02 | 0.09 | 0.07 | 0.13 | 0.07 | 0.01 | 0.10 | -0.02 | -0.06 | -0.19 | -0.04 | 0.13 | 0.22 | -0.03 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 3.04 | 1.32 |
| 2013 | 1.22 | 2.46 | 0.24 |
| 2014 | 1.38 | -0.32 | -1.93 |
| 2015 | 1.17 | -0.74 | -2.08 |
| 2016 | 0.51 | 2.27 | 0.62 |
| 2017 | 0.73 | 1.15 | -0.74 |
| 2018 | 0.90 | 0.17 | -1.23 |
| 2019 | 1.21 | 1.22 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.82 | 1.34 |
