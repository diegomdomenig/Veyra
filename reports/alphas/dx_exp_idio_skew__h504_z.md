# dx_exp_idio_skew__h504_z

Minus walk-forward expected idiosyncratic skewness (skewness over H sessions predicted from predictors H sessions earlier) [H=504, z].

Family D, catalogue idea V4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.71% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.11 | 0.02 | 0.01 | 0.16 | 0.80 | 0.01 | 0.26 | 0.04 | -0.28 | -0.27 | -0.19 | -0.23 | 0.20 | 0.72 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.28 | -0.25% | 0.91% | 7.2% |
| 2 | 0.03 | 0.26 | 0.09% | 0.49% | 3.9% |
| 5 | 0.06 | 0.26 | 0.19% | 0.39% | 3.1% |
| 10 | 0.08 | 0.27 | 0.26% | 0.34% | 2.7% |
| 20 | 0.11 | 0.28 | 0.33% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.46 | 0.45 | 0.44 | 0.46 | 0.46 | 0.46 | 0.47 | 0.46 | 0.46 | 0.46 | 0.47 | 0.50 | 0.50 | 0.49 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | -0.39 | -0.63 |
| 2013 | 0.43 | 0.89 | 0.62 |
| 2014 | 1.00 | 1.47 | 1.27 |
| 2015 | 0.89 | 1.30 | 1.10 |
| 2016 | -0.21 | -0.64 | -0.85 |
| 2017 | 0.77 | 1.00 | 0.84 |
| 2018 | 1.06 | 0.45 | 0.31 |
| 2019 | -0.49 | -1.10 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.51 | 0.48 |
