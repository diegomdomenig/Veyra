# dx_exp_idio_skew__h126_rank

Minus walk-forward expected idiosyncratic skewness (skewness over H sessions predicted from predictors H sessions earlier) [H=126, rank].

Family D, catalogue idea V4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.67% / -0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.13 | 0.00 | 0.02 | 0.07 | 0.88 | 0.01 | 0.36 | 0.02 | -0.26 | -0.30 | -0.25 | -0.29 | 0.19 | 0.83 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.18 | -0.64% | 0.97% | 7.7% |
| 2 | -0.03 | 0.20 | -0.11% | 0.50% | 4.0% |
| 5 | -0.01 | 0.19 | -0.03% | 0.40% | 3.2% |
| 10 | 0.00 | 0.18 | 0.01% | 0.35% | 2.7% |
| 20 | 0.01 | 0.18 | 0.04% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.59 | 0.59 | 0.57 | 0.58 | 0.59 | 0.59 | 0.59 | 0.58 | 0.58 | 0.56 | 0.56 | 0.58 | 0.58 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.54 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | -0.01 | -0.22 |
| 2013 | 0.22 | -0.33 | -0.58 |
| 2014 | 0.52 | 0.04 | -0.18 |
| 2015 | 1.80 | 1.19 | 1.06 |
| 2016 | -0.37 | -0.82 | -0.99 |
| 2017 | 1.09 | 1.29 | 1.10 |
| 2018 | 1.14 | 0.53 | 0.37 |
| 2019 | -0.10 | -0.60 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.71 | 0.72 |
