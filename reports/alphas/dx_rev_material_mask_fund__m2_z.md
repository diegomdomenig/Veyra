# dx_rev_material_mask_fund__m2_z

rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (catalogue section 4, interaction 10) [m=2, z].

Family D, catalogue idea NWx4.10b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0094 |
| IC information ratio, annualised | 2.88 |
| IC t-stat (Newey-West, 10 lags) | 5.87 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.43 |
| Sharpe, gross, best half-life | 1.10 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 26.3% |
| cost-model cost a year | 6.32% |
| long leg / short leg excess return a year | 1.39% / 1.94% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 92% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.33 | 0.12 | -0.15 | -0.06 | 0.08 | -0.41 | -0.50 | -0.21 | -0.12 | 0.15 | 0.21 | 0.13 | 0.24 | -0.08 | 0.50 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.40 | 1.43 | -15.26% | 18.43% | 146.3% |
| 2 | -2.02 | 1.68 | -5.11% | 9.12% | 72.4% |
| 5 | -0.64 | 1.77 | -1.70% | 6.13% | 48.6% |
| 10 | -0.15 | 1.54 | -0.42% | 4.48% | 35.6% |
| 20 | -0.07 | 1.10 | -0.21% | 3.31% | 26.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.94 | 0.09 | 0.06 | 0.12 | -0.04 | 0.01 | 0.17 | 0.18 | 0.02 | -0.10 | -0.05 | 0.12 | 0.07 | 0.06 | -0.14 | -0.12 | 0.14 | 0.17 | -0.07 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 2.81 | 1.53 |
| 2013 | 0.89 | 1.64 | 0.27 |
| 2014 | 1.34 | -0.41 | -1.37 |
| 2015 | 1.26 | -0.03 | -1.02 |
| 2016 | 0.89 | 2.53 | 1.37 |
| 2017 | 0.60 | 1.42 | 0.08 |
| 2018 | 1.05 | 0.31 | -0.92 |
| 2019 | 1.25 | 1.31 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 1.02 | 1.30 |
