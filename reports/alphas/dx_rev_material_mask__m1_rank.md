# dx_rev_material_mask__m1_rank

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (fade only no-news moves; catalogue section 4, interaction 10) [m=1, rank].

Family D, catalogue idea NWx4.10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 3.61 |
| IC t-stat (Newey-West, 10 lags) | 7.69 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.41 |
| Sharpe, gross, best half-life | 1.66 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 25.8% |
| cost-model cost a year | 4.67% |
| long leg / short leg excess return a year | 1.86% / 1.59% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 79% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | 0.02 | -0.10 | -0.03 | 0.09 | -0.43 | -0.42 | -0.19 | -0.12 | 0.14 | 0.27 | 0.13 | 0.27 | -0.08 | 0.43 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.92 | 2.41 | -14.32% | 17.94% | 142.4% |
| 2 | -2.34 | 2.81 | -4.13% | 8.84% | 70.1% |
| 5 | -0.76 | 2.71 | -1.39% | 6.07% | 48.2% |
| 10 | -0.18 | 2.29 | -0.35% | 4.45% | 35.3% |
| 20 | -0.04 | 1.66 | -0.08% | 3.25% | 25.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 0.16 | 0.09 | 0.24 | -0.10 | -0.00 | 0.14 | 0.18 | 0.17 | 0.03 | 0.10 | 0.22 | 0.04 | -0.02 | -0.10 | 0.00 | 0.13 | 0.22 | 0.01 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.01 | 3.96 | 1.94 |
| 2013 | 1.48 | 2.97 | 0.73 |
| 2014 | 1.47 | 0.47 | -1.29 |
| 2015 | 1.21 | 0.51 | -0.90 |
| 2016 | 0.69 | 2.81 | 1.19 |
| 2017 | 0.84 | 1.38 | -0.64 |
| 2018 | 0.94 | 0.89 | -0.64 |
| 2019 | 1.00 | 1.25 | -0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.99 | 1.50 |
