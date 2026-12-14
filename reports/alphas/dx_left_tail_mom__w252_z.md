# dx_left_tail_mom__w252_z

Expected shortfall (mean of the worst 5% daily log returns) over the last W sessions (left-tail momentum) [W=252, z].

Family D, catalogue idea V1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.29** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.29% / 1.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.46 | 0.31 | -0.01 | -0.34 | 0.26 | 0.08 | 0.05 | 0.34 | 0.08 | 0.01 | 0.27 | 0.12 | -0.12 | 0.55 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.56 | 0.40% | 0.85% | 6.7% |
| 2 | 0.26 | 0.56 | 0.70% | 0.53% | 4.2% |
| 5 | 0.28 | 0.54 | 0.73% | 0.45% | 3.5% |
| 10 | 0.29 | 0.54 | 0.74% | 0.40% | 3.2% |
| 20 | 0.29 | 0.53 | 0.75% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.35 | 0.34 | 0.33 | 0.35 | 0.35 | 0.35 | 0.36 | 0.35 | 0.36 | 0.37 | 0.36 | 0.36 | 0.35 | 0.33 | 0.33 | 0.33 | 0.33 | 0.34 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 0.55 | 0.28 |
| 2013 | 0.78 | 0.30 | 0.01 |
| 2014 | 0.34 | 1.57 | 1.33 |
| 2015 | 0.43 | 0.91 | 0.69 |
| 2016 | 0.16 | 0.37 | 0.17 |
| 2017 | 0.45 | 0.46 | 0.21 |
| 2018 | -0.16 | -0.36 | -0.63 |
| 2019 | 0.20 | 0.41 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.33 | 0.19 |
