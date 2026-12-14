# dx_rev_material_mask_fund

rx_fund_rev1_style (style-kNN peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (catalogue section 4, interaction 10) [m=2, rank].

Family D, catalogue idea NWx4.10b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0099 |
| IC information ratio, annualised | 2.97 |
| IC t-stat (Newey-West, 10 lags) | 6.03 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.77 |
| Sharpe, gross, best half-life | 1.33 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 28.0% |
| cost-model cost a year | 5.85% |
| long leg / short leg excess return a year | 1.61% / 1.69% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 92% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.32 | 0.11 | -0.14 | -0.05 | 0.08 | -0.43 | -0.49 | -0.21 | -0.13 | 0.15 | 0.21 | 0.14 | 0.24 | -0.07 | 0.50 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.81 | 1.77 | -14.37% | 17.39% | 138.0% |
| 2 | -2.58 | 2.18 | -5.29% | 9.52% | 75.6% |
| 5 | -0.95 | 2.20 | -2.04% | 6.55% | 52.0% |
| 10 | -0.33 | 1.89 | -0.74% | 4.81% | 38.2% |
| 20 | -0.19 | 1.33 | -0.47% | 3.53% | 28.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.99 | 0.10 | 0.11 | 0.11 | -0.06 | 0.02 | 0.16 | 0.19 | 0.03 | -0.12 | -0.03 | 0.16 | 0.08 | 0.05 | -0.17 | -0.18 | 0.15 | 0.15 | -0.03 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 3.19 | 1.58 |
| 2013 | 0.89 | 2.68 | 0.81 |
| 2014 | 1.37 | -0.39 | -1.67 |
| 2015 | 1.37 | 0.16 | -1.16 |
| 2016 | 1.02 | 2.48 | 0.97 |
| 2017 | 0.62 | 1.54 | -0.24 |
| 2018 | 1.00 | 0.11 | -1.37 |
| 2019 | 1.36 | 1.74 | 0.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 1.08 | 1.37 |
