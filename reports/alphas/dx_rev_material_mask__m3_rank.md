# dx_rev_material_mask__m3_rank

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (fade only no-news moves; catalogue section 4, interaction 10) [m=3, rank].

Family D, catalogue idea NWx4.10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0106 |
| IC information ratio, annualised | 3.60 |
| IC t-stat (Newey-West, 10 lags) | 7.52 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.23 |
| Sharpe, gross, best half-life | 1.54 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 28.2% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year | 2.06% / 1.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | 0.01 | -0.10 | -0.04 | 0.08 | -0.47 | -0.45 | -0.19 | -0.13 | 0.15 | 0.30 | 0.15 | 0.28 | -0.10 | 0.51 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.61 | 2.23 | -13.93% | 17.29% | 137.2% |
| 2 | -2.86 | 2.56 | -5.24% | 9.69% | 76.9% |
| 5 | -1.13 | 2.49 | -2.16% | 6.66% | 52.9% |
| 10 | -0.43 | 2.13 | -0.86% | 4.88% | 38.7% |
| 20 | -0.20 | 1.54 | -0.44% | 3.56% | 28.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.06 | 0.15 | 0.05 | 0.17 | -0.10 | 0.02 | 0.11 | 0.15 | 0.18 | 0.07 | 0.09 | 0.18 | 0.00 | -0.01 | -0.13 | -0.02 | 0.11 | 0.15 | -0.01 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.82 | 3.62 | 1.65 |
| 2013 | 1.41 | 2.74 | 0.34 |
| 2014 | 1.50 | 0.55 | -1.25 |
| 2015 | 1.20 | -0.09 | -1.52 |
| 2016 | 0.58 | 3.14 | 1.44 |
| 2017 | 0.98 | 1.35 | -0.70 |
| 2018 | 1.03 | 0.84 | -0.77 |
| 2019 | 0.99 | 1.09 | -0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 1.00 | 1.40 |
