# dx_rev_material_mask_newsgraph__m1_rank

rx_news_rev1_nonews (news co-mention peer-spread reversal on sessions without an article naming the stock) with names that have a Jev article of materiality >= m or an 8-K known that session also taken out (catalogue section 4, interaction 10) [m=1, rank].

Family D, catalogue idea NWx4.10c; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 2.75 |
| IC t-stat (Newey-West, 10 lags) | 6.15 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.87 |
| Sharpe, gross, best half-life | 1.02 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 22.0% |
| cost-model cost a year | 4.59% |
| long leg / short leg excess return a year | 0.70% / 1.42% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.25 | 0.05 | -0.10 | -0.05 | 0.14 | -0.45 | -0.37 | -0.18 | -0.14 | 0.13 | 0.21 | 0.11 | 0.21 | -0.08 | 0.40 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.88 | 1.87 | -15.29% | 18.27% | 145.0% |
| 2 | -2.48 | 2.02 | -4.24% | 7.44% | 59.1% |
| 5 | -1.20 | 1.83 | -2.13% | 5.11% | 40.6% |
| 10 | -0.67 | 1.47 | -1.25% | 3.76% | 29.8% |
| 20 | -0.44 | 1.02 | -0.90% | 2.77% | 22.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.17 | 0.07 | 0.08 | -0.07 | -0.04 | 0.13 | 0.10 | -0.10 | -0.07 | -0.02 | 0.13 | -0.05 | -0.03 | -0.09 | -0.10 | 0.06 | 0.10 | 0.03 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 2.12 | 0.49 |
| 2013 | 1.03 | 2.45 | 0.65 |
| 2014 | 1.41 | -0.74 | -2.18 |
| 2015 | 1.18 | 0.06 | -1.21 |
| 2016 | 1.00 | 2.57 | 1.04 |
| 2017 | 0.50 | 0.77 | -0.76 |
| 2018 | 0.55 | 0.29 | -0.94 |
| 2019 | 0.71 | 1.20 | -0.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.86 | 1.43 |
