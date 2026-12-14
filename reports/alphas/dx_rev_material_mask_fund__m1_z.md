# dx_rev_material_mask_fund__m1_z

rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (catalogue section 4, interaction 10) [m=1, z].

Family D, catalogue idea NWx4.10b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.79 |
| IC t-stat (Newey-West, 10 lags) | 5.75 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, best half-life | 1.00 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 24.7% |
| cost-model cost a year | 6.01% |
| long leg / short leg excess return a year | 1.12% / 1.81% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.33 | 0.14 | -0.15 | -0.06 | 0.10 | -0.39 | -0.49 | -0.19 | -0.13 | 0.13 | 0.20 | 0.11 | 0.23 | -0.07 | 0.47 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.45 | 1.44 | -15.55% | 18.79% | 149.1% |
| 2 | -1.80 | 1.78 | -4.43% | 8.56% | 67.9% |
| 5 | -0.56 | 1.78 | -1.44% | 5.76% | 45.7% |
| 10 | -0.17 | 1.47 | -0.47% | 4.21% | 33.4% |
| 20 | -0.14 | 1.00 | -0.42% | 3.12% | 24.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.10 | 0.08 | 0.17 | -0.04 | -0.02 | 0.20 | 0.19 | -0.01 | -0.12 | -0.05 | 0.13 | 0.06 | 0.05 | -0.13 | -0.12 | 0.17 | 0.18 | -0.04 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 2.88 | 1.55 |
| 2013 | 0.83 | 1.43 | 0.12 |
| 2014 | 1.27 | -0.84 | -1.77 |
| 2015 | 1.20 | -0.03 | -1.00 |
| 2016 | 1.01 | 2.40 | 1.29 |
| 2017 | 0.56 | 1.44 | 0.13 |
| 2018 | 0.94 | 0.62 | -0.50 |
| 2019 | 1.20 | 1.07 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.95 | 1.36 |
