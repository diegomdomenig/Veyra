# dx_rev_material_mask__m2_z

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (fade only no-news moves; catalogue section 4, interaction 10) [m=2, z].

Family D, catalogue idea NWx4.10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0111 |
| IC information ratio, annualised | 3.74 |
| IC t-stat (Newey-West, 10 lags) | 7.80 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.38 |
| Sharpe, gross, best half-life | 1.47 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 25.5% |
| cost-model cost a year | 4.57% |
| long leg / short leg excess return a year | 1.82% / 1.39% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.27 | -0.00 | -0.10 | -0.03 | 0.07 | -0.45 | -0.44 | -0.19 | -0.10 | 0.16 | 0.28 | 0.15 | 0.28 | -0.09 | 0.48 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.00 | 2.38 | -14.45% | 18.50% | 146.9% |
| 2 | -2.39 | 2.54 | -4.50% | 9.05% | 71.9% |
| 5 | -0.89 | 2.40 | -1.71% | 6.07% | 48.1% |
| 10 | -0.32 | 2.03 | -0.63% | 4.41% | 35.0% |
| 20 | -0.13 | 1.47 | -0.29% | 3.21% | 25.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.11 | 0.15 | 0.06 | 0.20 | -0.14 | 0.03 | 0.11 | 0.16 | 0.17 | 0.06 | 0.06 | 0.19 | 0.04 | -0.00 | -0.10 | -0.01 | 0.13 | 0.19 | 0.01 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.76 | 3.20 | 1.39 |
| 2013 | 1.54 | 2.64 | 0.41 |
| 2014 | 1.59 | 0.53 | -1.12 |
| 2015 | 1.28 | 0.11 | -1.20 |
| 2016 | 0.63 | 2.89 | 1.34 |
| 2017 | 0.97 | 1.28 | -0.61 |
| 2018 | 1.03 | 0.58 | -0.85 |
| 2019 | 1.07 | 1.35 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 1.06 | 1.43 |
