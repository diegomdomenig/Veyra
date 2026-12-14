# dx_breadth_change__n4_rank

Change in 13F breadth (holders among filers present in both quarters) over the last 4 quarter(s), residual on 12-1 momentum [n=4, rank].

Family D, catalogue idea O9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 0.14% / 0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.03 | 0.02 | -0.02 | -0.01 | 0.11 | 0.14 | -0.03 | 0.51 | -0.07 | -0.18 | -0.21 | -0.08 | -0.15 | 0.25 | 0.38 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.13 | -0.76% | 0.72% | 5.7% |
| 2 | -0.28 | 0.15 | -0.44% | 0.44% | 3.5% |
| 5 | -0.24 | 0.14 | -0.38% | 0.37% | 2.9% |
| 10 | -0.22 | 0.14 | -0.35% | 0.33% | 2.6% |
| 20 | -0.19 | 0.16 | -0.29% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.27 | 0.28 | 0.27 | 0.26 | 0.26 | 0.25 | 0.26 | 0.25 | 0.24 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 | 0.23 | 0.25 | 0.23 | 0.21 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | -0.36 | -0.75 |
| 2013 | -0.16 | -0.76 | -1.16 |
| 2014 | 0.39 | 1.33 | 0.88 |
| 2015 | 0.61 | 1.35 | 0.97 |
| 2016 | -0.00 | -1.50 | -1.75 |
| 2017 | 0.84 | 2.05 | 1.62 |
| 2018 | 0.09 | 0.87 | 0.51 |
| 2019 | 0.29 | -0.31 | -0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.22 | 0.79 |
