# dx_exp_idio_skew__h126_z

Minus walk-forward expected idiosyncratic skewness (skewness over H sessions predicted from predictors H sessions earlier) [H=126, z].

Family D, catalogue idea V4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.65% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.12 | 0.01 | 0.04 | 0.07 | 0.89 | 0.02 | 0.36 | 0.01 | -0.26 | -0.32 | -0.25 | -0.29 | 0.19 | 0.86 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.26 | -0.20% | 0.95% | 7.6% |
| 2 | 0.06 | 0.25 | 0.22% | 0.52% | 4.1% |
| 5 | 0.08 | 0.25 | 0.32% | 0.41% | 3.3% |
| 10 | 0.10 | 0.26 | 0.40% | 0.36% | 2.9% |
| 20 | 0.12 | 0.26 | 0.47% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.61 | 0.60 | 0.60 | 0.60 | 0.62 | 0.62 | 0.61 | 0.61 | 0.61 | 0.60 | 0.60 | 0.62 | 0.62 | 0.61 | 0.61 | 0.61 | 0.61 | 0.60 | 0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | -0.04 | -0.22 |
| 2013 | 0.17 | -0.06 | -0.29 |
| 2014 | 0.46 | 0.41 | 0.22 |
| 2015 | 2.02 | 1.22 | 1.11 |
| 2016 | -0.28 | -0.98 | -1.12 |
| 2017 | 1.08 | 1.21 | 1.05 |
| 2018 | 1.17 | 0.59 | 0.45 |
| 2019 | -0.14 | -0.44 | -0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.76 | 0.62 |
