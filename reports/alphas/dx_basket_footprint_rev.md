# dx_basket_footprint_rev

Minus today's excess basket component: (today's 5-minute beta on the sector ETF - its trailing W-session beta) x the ETF's return to 15:30 [beta window=63, rank].

Family D, catalogue idea M4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.20 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **-1.85** |
| Sharpe, net, traded one session later | -2.00 |
| Sharpe, net of the cost model ($100M) | -3.14 |
| annual return, net of 5 bps | -2.93% |
| daily turnover | 28.5% |
| cost-model cost a year | 5.66% |
| long leg / short leg excess return a year | 0.42% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.07 | 0.03 | -0.02 | -0.02 | 0.19 | -0.11 | 0.07 | 0.06 | -0.04 | 0.01 | -0.08 | 0.05 | -0.00 | 0.07 | -2.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.71 | 0.64 | -16.24% | 16.97% | 134.7% |
| 2 | -6.05 | 0.49 | -9.46% | 9.98% | 79.2% |
| 5 | -3.96 | 0.57 | -6.14% | 6.77% | 53.7% |
| 10 | -2.69 | 0.64 | -4.18% | 4.93% | 39.1% |
| 20 | -1.85 | 0.57 | -2.93% | 3.59% | 28.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.02 | 0.01 | -0.05 | 0.12 | 0.10 | -0.03 | 0.06 | -0.08 | -0.06 | 0.06 | 0.20 | 0.14 | 0.08 | -0.00 | 0.08 | 0.07 | -0.00 | 0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 1.15 | -1.18 |
| 2013 | 0.38 | 1.29 | -1.37 |
| 2014 | 0.33 | 0.63 | -2.47 |
| 2015 | 0.56 | 1.27 | -0.93 |
| 2016 | 0.15 | 0.67 | -1.43 |
| 2017 | 0.06 | -0.42 | -3.10 |
| 2018 | 0.33 | 0.41 | -2.08 |
| 2019 | 0.13 | -0.46 | -2.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.45 | 0.26 |
