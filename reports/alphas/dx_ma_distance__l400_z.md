# dx_ma_distance__l400_z

log(short / long moving average of the total-return index), short = long / 10, over 252-session volatility [long MA=400, z].

Family D, catalogue idea P1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.83% / 0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.12 | 0.00 | 0.04 | 0.03 | 0.91 | 0.01 | 0.41 | 0.09 | -0.27 | -0.30 | -0.25 | -0.28 | 0.16 | 0.91 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.37 | 0.91% | 0.42% | 3.3% |
| 2 | 0.25 | 0.39 | 1.05% | 0.35% | 2.8% |
| 5 | 0.26 | 0.40 | 1.10% | 0.33% | 2.6% |
| 10 | 0.27 | 0.40 | 1.12% | 0.31% | 2.5% |
| 20 | 0.28 | 0.41 | 1.16% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.98 | 0.98 | 0.98 | 0.98 | 0.99 | 1.00 | 1.00 | 0.99 | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | 1.00 | 0.99 | 1.00 | 0.99 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.82 | 0.18 | 0.04 |
| 2013 | 0.83 | 0.73 | 0.56 |
| 2014 | 0.88 | 0.58 | 0.38 |
| 2015 | 2.60 | 1.59 | 1.48 |
| 2016 | -0.51 | -1.16 | -1.28 |
| 2017 | 1.21 | 1.32 | 1.18 |
| 2018 | 1.37 | 0.61 | 0.48 |
| 2019 | 0.60 | -0.23 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 1.13 | 1.05 |
