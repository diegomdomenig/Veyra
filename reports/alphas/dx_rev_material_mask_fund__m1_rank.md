# dx_rev_material_mask_fund__m1_rank

rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (catalogue section 4, interaction 10) [m=1, rank].

Family D, catalogue idea NWx4.10b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 2.90 |
| IC t-stat (Newey-West, 10 lags) | 5.95 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.74 |
| Sharpe, gross, best half-life | 1.22 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 26.2% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year | 1.40% / 1.56% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.32 | 0.12 | -0.14 | -0.04 | 0.10 | -0.41 | -0.48 | -0.19 | -0.14 | 0.13 | 0.20 | 0.12 | 0.23 | -0.06 | 0.47 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.95 | 1.74 | -14.83% | 17.84% | 141.6% |
| 2 | -2.37 | 2.22 | -4.73% | 8.91% | 70.8% |
| 5 | -0.88 | 2.16 | -1.84% | 6.13% | 48.6% |
| 10 | -0.34 | 1.79 | -0.76% | 4.50% | 35.7% |
| 20 | -0.24 | 1.22 | -0.59% | 3.30% | 26.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.11 | 0.12 | 0.16 | -0.06 | 0.01 | 0.19 | 0.20 | 0.01 | -0.15 | -0.04 | 0.16 | 0.07 | 0.04 | -0.16 | -0.16 | 0.17 | 0.15 | -0.02 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 3.26 | 1.67 |
| 2013 | 0.82 | 2.49 | 0.73 |
| 2014 | 1.33 | -0.81 | -2.05 |
| 2015 | 1.31 | 0.17 | -1.12 |
| 2016 | 1.15 | 2.32 | 0.87 |
| 2017 | 0.59 | 1.49 | -0.22 |
| 2018 | 0.90 | 0.36 | -1.01 |
| 2019 | 1.33 | 1.51 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 1.03 | 1.44 |
