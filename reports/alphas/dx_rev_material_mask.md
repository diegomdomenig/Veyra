# dx_rev_material_mask

rx_sim_txt_rev1_vs (peer-spread reversal) with names that have a Jev article of materiality >= m or an 8-K known that session taken out of the book (fade only no-news moves; catalogue section 4, interaction 10) [m=2, rank].

Family D, catalogue idea NWx4.10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 3.67 |
| IC t-stat (Newey-West, 10 lags) | 7.65 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.39 |
| Sharpe, gross, best half-life | 1.59 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 27.6% |
| cost-model cost a year | 4.95% |
| long leg / short leg excess return a year | 1.93% / 1.48% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.27 | 0.01 | -0.09 | -0.04 | 0.07 | -0.45 | -0.43 | -0.19 | -0.11 | 0.15 | 0.28 | 0.14 | 0.28 | -0.09 | 0.47 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.68 | 2.39 | -13.91% | 17.50% | 138.9% |
| 2 | -2.69 | 2.70 | -4.83% | 9.44% | 74.9% |
| 5 | -1.03 | 2.59 | -1.91% | 6.49% | 51.5% |
| 10 | -0.38 | 2.19 | -0.73% | 4.76% | 37.8% |
| 20 | -0.16 | 1.59 | -0.35% | 3.47% | 27.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.15 | 0.07 | 0.19 | -0.12 | 0.01 | 0.10 | 0.16 | 0.17 | 0.06 | 0.08 | 0.19 | 0.03 | -0.01 | -0.12 | -0.02 | 0.12 | 0.19 | 0.01 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.85 | 3.34 | 1.40 |
| 2013 | 1.47 | 2.80 | 0.37 |
| 2014 | 1.54 | 0.64 | -1.17 |
| 2015 | 1.25 | 0.19 | -1.25 |
| 2016 | 0.62 | 2.81 | 1.12 |
| 2017 | 0.93 | 1.61 | -0.49 |
| 2018 | 1.00 | 0.79 | -0.80 |
| 2019 | 1.08 | 1.38 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 1.02 | 1.44 |
