# dx_insider_buy_drift_sw__h20_z

IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=20, z].

Family D, catalogue idea IN1x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0135 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year | -0.58% / 1.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.06 | -0.06 | -0.01 | 0.03 | -0.27 | -0.03 | -0.07 | 0.00 | 0.07 | 0.14 | 0.05 | 0.15 | -0.03 | 0.10 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.03 | -2.21% | 2.10% | 16.7% |
| 2 | -0.44 | 0.01 | -1.67% | 1.47% | 11.7% |
| 5 | -0.24 | 0.18 | -0.78% | 1.11% | 8.8% |
| 10 | -0.14 | 0.24 | -0.39% | 0.82% | 6.5% |
| 20 | -0.13 | 0.19 | -0.35% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.60 | 0.55 | 0.48 | 0.53 | 0.61 | 0.64 | 0.60 | 0.64 | 0.73 | 0.78 | 0.72 | 0.79 | 0.79 | 0.75 | 0.74 | 0.64 | 0.68 | 0.65 | 0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.45 | -1.30 | -1.63 |
| 2013 | 0.10 | 1.67 | 1.32 |
| 2014 | 1.06 | -1.07 | -1.39 |
| 2015 | 0.55 | -0.38 | -0.68 |
| 2016 | -0.08 | 0.82 | 0.52 |
| 2017 | 0.75 | 0.38 | 0.10 |
| 2018 | -0.30 | 0.11 | -0.25 |
| 2019 | 0.75 | 1.49 | 1.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.54 | 0.39 |
