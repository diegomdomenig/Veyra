# dx_rev_material_mask_fund__m3_rank

rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (catalogue section 4, interaction 10) [m=3, rank].

Family D, catalogue idea NWx4.10b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 2.93 |
| IC t-stat (Newey-West, 10 lags) | 5.99 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.67 |
| Sharpe, gross, best half-life | 1.35 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 28.7% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year | 1.81% / 1.62% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.33 | 0.11 | -0.14 | -0.05 | 0.09 | -0.44 | -0.51 | -0.21 | -0.14 | 0.15 | 0.22 | 0.14 | 0.25 | -0.08 | 0.54 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.70 | 1.67 | -14.30% | 17.16% | 136.2% |
| 2 | -2.69 | 2.09 | -5.63% | 9.79% | 77.7% |
| 5 | -1.02 | 2.15 | -2.24% | 6.73% | 53.4% |
| 10 | -0.34 | 1.88 | -0.79% | 4.94% | 39.2% |
| 20 | -0.16 | 1.35 | -0.42% | 3.62% | 28.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.10 | 0.09 | 0.09 | -0.06 | 0.03 | 0.17 | 0.17 | 0.03 | -0.11 | -0.04 | 0.16 | 0.05 | 0.04 | -0.20 | -0.18 | 0.14 | 0.11 | -0.04 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 3.27 | 1.68 |
| 2013 | 0.84 | 2.57 | 0.69 |
| 2014 | 1.41 | -0.35 | -1.63 |
| 2015 | 1.35 | 0.07 | -1.23 |
| 2016 | 0.99 | 2.78 | 1.28 |
| 2017 | 0.66 | 1.50 | -0.29 |
| 2018 | 1.00 | 0.30 | -1.24 |
| 2019 | 1.27 | 1.51 | 0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 1.08 | 1.36 |
