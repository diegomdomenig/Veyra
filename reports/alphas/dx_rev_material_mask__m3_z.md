# dx_rev_material_mask__m3_z

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (fade only no-news moves; catalogue section 4, interaction 10) [m=3, z].

Family D, catalogue idea NWx4.10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0108 |
| IC information ratio, annualised | 3.66 |
| IC t-stat (Newey-West, 10 lags) | 7.69 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.13 |
| Sharpe, gross, best half-life | 1.31 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 25.8% |
| cost-model cost a year | 4.63% |
| long leg / short leg excess return a year | 1.79% / 1.17% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | 0.01 | -0.10 | -0.03 | 0.09 | -0.47 | -0.47 | -0.18 | -0.12 | 0.15 | 0.30 | 0.16 | 0.28 | -0.10 | 0.53 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.86 | 2.13 | -14.64% | 18.37% | 145.8% |
| 2 | -2.62 | 2.26 | -5.10% | 9.26% | 73.5% |
| 5 | -1.09 | 2.16 | -2.15% | 6.18% | 49.0% |
| 10 | -0.47 | 1.84 | -0.95% | 4.48% | 35.6% |
| 20 | -0.26 | 1.31 | -0.58% | 3.25% | 25.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.08 | 0.14 | 0.05 | 0.17 | -0.12 | 0.04 | 0.12 | 0.15 | 0.17 | 0.07 | 0.07 | 0.18 | 0.02 | -0.00 | -0.12 | -0.01 | 0.12 | 0.14 | 0.00 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 3.36 | 1.59 |
| 2013 | 1.46 | 2.40 | 0.23 |
| 2014 | 1.56 | 0.41 | -1.22 |
| 2015 | 1.25 | -0.31 | -1.59 |
| 2016 | 0.59 | 3.22 | 1.68 |
| 2017 | 1.06 | 0.86 | -0.92 |
| 2018 | 1.04 | 0.56 | -0.89 |
| 2019 | 0.97 | 0.81 | -0.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 1.04 | 1.39 |
