# dx_basket_footprint_rev__b21_z

Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its trailing W-session beta) x the ETF's return to 15:30 [beta window=21, z].

Family D, catalogue idea M4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-1.51** |
| Sharpe, net, traded one session later | -1.50 |
| Sharpe, net of the cost model ($100M) | -2.90 |
| annual return, net of 5 bps | -2.91% |
| daily turnover | 24.5% |
| cost-model cost a year | 5.77% |
| long leg / short leg excess return a year | -0.01% / 0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.07 | 0.02 | 0.01 | -0.00 | 0.19 | -0.11 | 0.11 | 0.01 | -0.05 | -0.02 | -0.10 | 0.02 | -0.01 | 0.07 | -1.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.49 | 0.10 | -18.82% | 18.79% | 149.2% |
| 2 | -4.71 | 0.09 | -9.37% | 9.30% | 73.8% |
| 5 | -3.04 | 0.22 | -5.81% | 5.98% | 47.5% |
| 10 | -2.10 | 0.29 | -3.97% | 4.27% | 33.9% |
| 20 | -1.51 | 0.22 | -2.91% | 3.09% | 24.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.02 | -0.00 | -0.07 | 0.19 | -0.01 | 0.05 | 0.02 | -0.15 | -0.07 | -0.00 | 0.08 | 0.22 | 0.09 | -0.03 | -0.00 | 0.12 | 0.01 | 0.01 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 0.84 | -0.89 |
| 2013 | 0.21 | 1.28 | -0.62 |
| 2014 | 0.42 | 0.14 | -2.06 |
| 2015 | 0.35 | 0.22 | -1.28 |
| 2016 | 0.20 | 0.21 | -1.36 |
| 2017 | 0.04 | -1.73 | -3.86 |
| 2018 | 0.10 | 1.55 | -0.37 |
| 2019 | 0.17 | -0.72 | -2.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.37 | 0.15 |
