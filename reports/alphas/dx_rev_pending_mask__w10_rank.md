# dx_rev_pending_mask__w10_rank

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a pending event taken out of the book: an earnings release expected within w sessions, a merger/tender/going-private filing in the last 126 sessions, or a filtered insider purchase in the last 3 (catalogue section 4, interaction 11) [w=10, rank].

Family D, catalogue idea NWx4.11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.49 |
| IC t-stat (Newey-West, 10 lags) | 5.33 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, best half-life | 0.86 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.28% |
| daily turnover | 22.5% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year | 1.28% / 0.54% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 68% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.26 | -0.01 | -0.08 | -0.05 | 0.06 | -0.51 | -0.35 | -0.20 | -0.12 | 0.16 | 0.27 | 0.17 | 0.24 | -0.10 | 0.45 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.74 | 1.30 | -15.22% | 17.24% | 136.8% |
| 2 | -3.23 | 1.48 | -5.48% | 7.75% | 61.5% |
| 5 | -1.68 | 1.45 | -2.98% | 5.30% | 42.1% |
| 10 | -0.97 | 1.22 | -1.83% | 3.88% | 30.8% |
| 20 | -0.61 | 0.86 | -1.28% | 2.84% | 22.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.05 | 0.04 | 0.04 | -0.13 | -0.04 | 0.07 | 0.08 | 0.17 | 0.10 | -0.06 | 0.11 | -0.01 | -0.11 | -0.20 | -0.02 | 0.14 | 0.24 | 0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 3.05 | 1.53 |
| 2013 | 0.96 | 1.50 | -0.46 |
| 2014 | 1.24 | -0.73 | -2.27 |
| 2015 | 1.11 | -1.05 | -2.29 |
| 2016 | 0.32 | 2.50 | 0.94 |
| 2017 | 0.68 | 1.27 | -0.48 |
| 2018 | 0.71 | -0.18 | -1.50 |
| 2019 | 1.01 | 1.15 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.68 | 1.21 |
