# dx_vol_of_vol__w32_rank

Minus the standard deviation of log daily realised variance (5-minute, to 15:30) over W sessions [W=32, rank].

Family D, catalogue idea V3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 6.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.24% / 0.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | 0.18 | -0.05 | -0.03 | -0.03 | -0.11 | -0.01 | -0.12 | -0.24 | 0.06 | 0.06 | -0.03 | -0.08 | -0.01 | 0.15 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.44 | -1.86% | 2.30% | 18.2% |
| 2 | -0.65 | 0.35 | -1.02% | 1.32% | 10.5% |
| 5 | -0.49 | 0.31 | -0.77% | 1.00% | 8.0% |
| 10 | -0.46 | 0.21 | -0.73% | 0.81% | 6.4% |
| 20 | -0.50 | 0.05 | -0.80% | 0.64% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.24 | 0.23 | 0.18 | 0.17 | 0.12 | 0.12 | 0.13 | 0.11 | 0.07 | 0.08 | 0.06 | 0.07 | 0.02 | -0.00 | -0.03 | -0.04 | -0.03 | -0.05 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 0.18 | -0.48 |
| 2013 | -0.02 | -0.77 | -1.49 |
| 2014 | 0.22 | 0.67 | -0.03 |
| 2015 | 0.39 | -0.17 | -0.72 |
| 2016 | 0.80 | 1.40 | 0.80 |
| 2017 | 0.58 | -1.11 | -1.96 |
| 2018 | 0.09 | -0.66 | -1.35 |
| 2019 | 0.05 | 1.92 | 1.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.41 | 0.21 |
