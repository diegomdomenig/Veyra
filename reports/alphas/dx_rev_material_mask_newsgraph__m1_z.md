# dx_rev_material_mask_newsgraph__m1_z

rx_news_rev1_nonews (news co-mention peer-spread reversal on sessions without an article naming the stock) with names that have a Jev article of materiality >= m or an 8-K known that session also taken out (catalogue section 4, interaction 10) [m=1, z].

Family D, catalogue idea NWx4.10c; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 2.65 |
| IC t-stat (Newey-West, 10 lags) | 5.86 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.52 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 20.6% |
| cost-model cost a year | 4.84% |
| long leg / short leg excess return a year | 0.36% / 1.42% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.26 | 0.06 | -0.12 | -0.08 | 0.14 | -0.43 | -0.39 | -0.17 | -0.14 | 0.13 | 0.21 | 0.09 | 0.21 | -0.08 | 0.40 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.30 | 1.52 | -16.08% | 19.18% | 152.2% |
| 2 | -1.97 | 1.60 | -4.06% | 7.12% | 56.5% |
| 5 | -0.95 | 1.43 | -2.01% | 4.77% | 37.9% |
| 10 | -0.58 | 1.11 | -1.28% | 3.49% | 27.7% |
| 20 | -0.44 | 0.73 | -1.06% | 2.59% | 20.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 0.13 | 0.03 | 0.06 | -0.05 | -0.05 | 0.12 | 0.10 | -0.11 | -0.05 | -0.02 | 0.15 | -0.08 | -0.04 | -0.09 | -0.03 | 0.07 | 0.10 | 0.02 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 1.72 | 0.33 |
| 2013 | 1.02 | 1.92 | 0.49 |
| 2014 | 1.52 | -1.15 | -2.19 |
| 2015 | 1.16 | -0.18 | -1.19 |
| 2016 | 0.78 | 2.54 | 1.28 |
| 2017 | 0.49 | 1.02 | -0.18 |
| 2018 | 0.46 | 0.36 | -0.70 |
| 2019 | 0.51 | 0.43 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.80 | 1.28 |
