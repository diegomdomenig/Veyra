# dx_basket_footprint_rev__b63_z

Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its trailing W-session beta) x the ETF's return to 15:30 [beta window=63, z].

Family D, catalogue idea M4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.34 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-1.28** |
| Sharpe, net, traded one session later | -1.32 |
| Sharpe, net of the cost model ($100M) | -2.64 |
| annual return, net of 5 bps | -2.49% |
| daily turnover | 24.9% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year | 0.19% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.09 | 0.02 | -0.01 | -0.02 | 0.19 | -0.16 | 0.08 | 0.03 | -0.03 | 0.00 | -0.07 | 0.04 | -0.01 | 0.08 | -1.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.13 | 0.22 | -18.52% | 18.76% | 148.9% |
| 2 | -4.49 | 0.21 | -9.17% | 9.34% | 74.1% |
| 5 | -2.87 | 0.37 | -5.57% | 6.04% | 47.9% |
| 10 | -1.90 | 0.48 | -3.65% | 4.32% | 34.3% |
| 20 | -1.28 | 0.46 | -2.49% | 3.14% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | -0.01 | -0.02 | -0.07 | 0.16 | 0.03 | -0.03 | 0.03 | -0.15 | -0.05 | 0.02 | 0.16 | 0.20 | 0.10 | -0.02 | 0.07 | 0.02 | -0.02 | 0.04 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.65 | 1.25 | -0.46 |
| 2013 | 0.37 | 1.34 | -0.49 |
| 2014 | 0.55 | 0.44 | -1.73 |
| 2015 | 0.47 | 0.91 | -0.67 |
| 2016 | -0.03 | 0.33 | -1.11 |
| 2017 | -0.02 | -0.90 | -2.86 |
| 2018 | 0.29 | 0.96 | -0.99 |
| 2019 | 0.20 | -0.70 | -2.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.44 | 0.25 |
