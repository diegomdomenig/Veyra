# dx_insider_buy_drift_sw__h80_z

IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=80, z].

Family D, catalogue idea IN1x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | -0.35% / 0.88% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.11 | -0.06 | -0.05 | -0.00 | 0.06 | -0.31 | -0.05 | -0.07 | -0.01 | 0.10 | 0.17 | 0.04 | 0.20 | -0.07 | 0.14 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.27 | -0.32% | 0.73% | 5.8% |
| 2 | -0.11 | 0.22 | -0.28% | 0.57% | 4.5% |
| 5 | -0.07 | 0.23 | -0.18% | 0.50% | 4.0% |
| 10 | -0.06 | 0.22 | -0.15% | 0.45% | 3.6% |
| 20 | -0.09 | 0.18 | -0.22% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.72 | 0.70 | 0.69 | 0.69 | 0.71 | 0.72 | 0.73 | 0.74 | 0.76 | 0.79 | 0.77 | 0.79 | 0.79 | 0.79 | 0.78 | 0.75 | 0.74 | 0.71 | 0.70 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.04 | -1.02 | -1.31 |
| 2013 | 0.74 | 1.46 | 1.15 |
| 2014 | 1.24 | -0.27 | -0.57 |
| 2015 | 0.67 | -0.60 | -0.86 |
| 2016 | 0.12 | 1.23 | 0.95 |
| 2017 | 0.86 | 0.62 | 0.37 |
| 2018 | 0.41 | -0.53 | -0.81 |
| 2019 | 0.54 | 1.03 | 0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 0.60 | 0.63 |
