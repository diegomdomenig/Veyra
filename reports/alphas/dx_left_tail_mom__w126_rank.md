# dx_left_tail_mom__w126_rank

Expected shortfall (mean of the worst 5% daily log returns) over the last W sessions (left-tail momentum) [W=126, rank].

Family D, catalogue idea V1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.93 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.00** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.75% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.05 | -0.08 | 0.10 | -0.09 | -0.18 | 0.35 | 0.09 | 0.06 | 0.33 | -0.05 | 0.01 | -0.15 | 0.00 | -0.07 | 0.33 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.49 | -0.47% | 1.11% | 8.8% |
| 2 | -0.03 | 0.47 | -0.06% | 0.66% | 5.2% |
| 5 | -0.00 | 0.42 | -0.00% | 0.52% | 4.2% |
| 10 | -0.03 | 0.36 | -0.05% | 0.45% | 3.6% |
| 20 | -0.07 | 0.28 | -0.14% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.28 | 0.30 | 0.29 | 0.28 | 0.30 | 0.31 | 0.31 | 0.32 | 0.32 | 0.30 | 0.30 | 0.26 | 0.27 | 0.27 | 0.25 | 0.27 | 0.27 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | -0.34 | -0.75 |
| 2013 | 0.40 | -0.24 | -0.79 |
| 2014 | 0.01 | 0.43 | -0.08 |
| 2015 | 1.12 | 2.43 | 1.99 |
| 2016 | -0.47 | -0.59 | -0.94 |
| 2017 | 0.08 | 1.20 | 0.68 |
| 2018 | 0.24 | 0.74 | 0.33 |
| 2019 | 0.27 | 0.21 | -0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.40 | 0.18 |
