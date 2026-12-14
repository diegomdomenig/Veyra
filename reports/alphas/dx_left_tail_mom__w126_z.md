# dx_left_tail_mom__w126_z

Expected shortfall (mean of the worst 5% daily log returns) over the last W sessions (left-tail momentum) [W=126, z].

Family D, catalogue idea V1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.32 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 0.34% / 1.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.20 | -0.36 | 0.28 | 0.05 | -0.29 | 0.47 | 0.12 | 0.12 | 0.31 | -0.04 | -0.08 | 0.06 | 0.00 | -0.04 | 0.56 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.60 | 0.22% | 1.12% | 8.9% |
| 2 | 0.23 | 0.58 | 0.61% | 0.68% | 5.4% |
| 5 | 0.26 | 0.56 | 0.69% | 0.55% | 4.4% |
| 10 | 0.28 | 0.56 | 0.75% | 0.48% | 3.8% |
| 20 | 0.30 | 0.56 | 0.81% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.39 | 0.37 | 0.37 | 0.36 | 0.36 | 0.38 | 0.41 | 0.42 | 0.42 | 0.43 | 0.42 | 0.41 | 0.39 | 0.40 | 0.38 | 0.36 | 0.39 | 0.40 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.48 | 0.50 | 0.24 |
| 2013 | 0.79 | 0.83 | 0.55 |
| 2014 | 0.27 | 1.71 | 1.44 |
| 2015 | 0.70 | 1.08 | 0.87 |
| 2016 | -0.11 | -0.65 | -0.88 |
| 2017 | 0.50 | 0.78 | 0.50 |
| 2018 | 0.04 | 0.40 | 0.12 |
| 2019 | 0.31 | 0.04 | -0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.37 | 0.09 |
