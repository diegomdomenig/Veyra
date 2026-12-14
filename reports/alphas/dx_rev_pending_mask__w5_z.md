# dx_rev_pending_mask__w5_z

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a pending event taken out of the book: an earnings release expected within w sessions, a merger/tender/going-private filing in the last 126 sessions, or a filtered insider purchase in the last 3 (catalogue section 4, interaction 11) [w=5, z].

Family D, catalogue idea NWx4.11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.99 |
| IC t-stat (Newey-West, 10 lags) | 6.30 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.43 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 22.3% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year | 1.14% / 0.40% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 74% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | -0.02 | -0.08 | -0.04 | 0.06 | -0.51 | -0.40 | -0.19 | -0.13 | 0.16 | 0.28 | 0.17 | 0.25 | -0.10 | 0.49 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.20 | 1.43 | -15.80% | 18.32% | 145.4% |
| 2 | -3.09 | 1.30 | -5.78% | 7.98% | 63.3% |
| 5 | -1.64 | 1.27 | -3.14% | 5.32% | 42.2% |
| 10 | -1.00 | 1.05 | -2.00% | 3.86% | 30.6% |
| 20 | -0.69 | 0.69 | -1.53% | 2.81% | 22.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.12 | -0.01 | 0.09 | -0.15 | 0.05 | 0.10 | 0.05 | 0.15 | 0.11 | -0.03 | 0.08 | -0.01 | -0.07 | -0.16 | -0.04 | 0.13 | 0.22 | 0.01 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 2.69 | 1.24 |
| 2013 | 1.12 | 1.62 | -0.25 |
| 2014 | 1.37 | -0.61 | -2.04 |
| 2015 | 1.22 | -1.25 | -2.43 |
| 2016 | 0.47 | 2.38 | 0.90 |
| 2017 | 0.81 | 0.79 | -0.78 |
| 2018 | 0.89 | -0.26 | -1.48 |
| 2019 | 1.16 | 0.91 | -0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.84 | 1.27 |
