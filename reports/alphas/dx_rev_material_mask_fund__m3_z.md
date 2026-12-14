# dx_rev_material_mask_fund__m3_z

rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (catalogue section 4, interaction 10) [m=3, z].

Family D, catalogue idea NWx4.10b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0092 |
| IC information ratio, annualised | 2.81 |
| IC t-stat (Newey-West, 10 lags) | 5.76 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, best half-life | 1.08 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 26.7% |
| cost-model cost a year | 6.41% |
| long leg / short leg excess return a year | 1.55% / 1.82% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.34 | 0.12 | -0.15 | -0.05 | 0.09 | -0.43 | -0.53 | -0.21 | -0.14 | 0.15 | 0.23 | 0.14 | 0.24 | -0.10 | 0.55 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.27 | 1.26 | -15.41% | 18.26% | 144.9% |
| 2 | -2.17 | 1.51 | -5.65% | 9.36% | 74.3% |
| 5 | -0.76 | 1.64 | -2.06% | 6.26% | 49.6% |
| 10 | -0.20 | 1.47 | -0.59% | 4.56% | 36.2% |
| 20 | -0.07 | 1.08 | -0.22% | 3.36% | 26.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.92 | 0.10 | 0.05 | 0.09 | -0.04 | 0.01 | 0.18 | 0.17 | 0.02 | -0.09 | -0.05 | 0.11 | 0.05 | 0.04 | -0.18 | -0.13 | 0.14 | 0.12 | -0.08 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 2.93 | 1.69 |
| 2013 | 0.83 | 1.52 | 0.14 |
| 2014 | 1.38 | -0.37 | -1.33 |
| 2015 | 1.22 | -0.20 | -1.17 |
| 2016 | 0.85 | 2.84 | 1.71 |
| 2017 | 0.64 | 1.25 | -0.09 |
| 2018 | 1.02 | 0.51 | -0.75 |
| 2019 | 1.15 | 0.91 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 1.00 | 1.29 |
