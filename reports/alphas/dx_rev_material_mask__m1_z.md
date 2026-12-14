# dx_rev_material_mask__m1_z

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (fade only no-news moves; catalogue section 4, interaction 10) [m=1, z].

Family D, catalogue idea NWx4.10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 3.66 |
| IC t-stat (Newey-West, 10 lags) | 7.80 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.38 |
| Sharpe, gross, best half-life | 1.56 |
| **Sharpe, net of 5 bps/side** | **-0.00** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 24.0% |
| cost-model cost a year | 4.33% |
| long leg / short leg excess return a year | 1.81% / 1.50% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 79% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.27 | 0.01 | -0.10 | -0.03 | 0.08 | -0.44 | -0.42 | -0.19 | -0.12 | 0.14 | 0.27 | 0.14 | 0.27 | -0.08 | 0.45 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.17 | 2.38 | -14.79% | 18.85% | 149.6% |
| 2 | -2.03 | 2.71 | -3.74% | 8.50% | 67.4% |
| 5 | -0.59 | 2.59 | -1.10% | 5.70% | 45.3% |
| 10 | -0.10 | 2.17 | -0.19% | 4.15% | 32.9% |
| 20 | -0.00 | 1.56 | -0.00% | 3.02% | 24.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.16 | 0.09 | 0.25 | -0.12 | 0.01 | 0.15 | 0.19 | 0.17 | 0.02 | 0.10 | 0.22 | 0.05 | -0.00 | -0.09 | 0.01 | 0.14 | 0.23 | 0.02 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.90 | 3.86 | 1.98 |
| 2013 | 1.53 | 2.76 | 0.70 |
| 2014 | 1.51 | 0.37 | -1.23 |
| 2015 | 1.26 | 0.47 | -0.80 |
| 2016 | 0.69 | 2.92 | 1.42 |
| 2017 | 0.89 | 1.14 | -0.68 |
| 2018 | 0.97 | 0.61 | -0.76 |
| 2019 | 0.96 | 1.28 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 1.03 | 1.47 |
