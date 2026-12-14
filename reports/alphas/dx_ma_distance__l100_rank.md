# dx_ma_distance__l100_rank

log(short / long moving average of the total-return index), short = long / 10, over 252-session volatility [long MA=100, rank].

Family D, catalogue idea P1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.29% / 0.15% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.19 | 0.10 | 0.04 | 0.04 | -0.02 | 0.80 | 0.09 | 0.27 | 0.16 | -0.24 | -0.27 | -0.27 | -0.25 | 0.13 | 0.75 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.18 | -1.57% | 0.79% | 6.3% |
| 2 | -0.41 | -0.10 | -1.22% | 0.67% | 5.3% |
| 5 | -0.29 | -0.02 | -0.88% | 0.57% | 4.5% |
| 10 | -0.18 | 0.06 | -0.57% | 0.50% | 3.9% |
| 20 | -0.07 | 0.13 | -0.25% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.34 | 0.37 | 0.39 | 0.42 | 0.46 | 0.48 | 0.49 | 0.50 | 0.51 | 0.53 | 0.55 | 0.57 | 0.57 | 0.58 | 0.60 | 0.63 | 0.65 | 0.67 | 0.68 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.14 | -1.26 | -1.48 |
| 2013 | 0.39 | 0.42 | 0.17 |
| 2014 | 0.49 | 0.82 | 0.58 |
| 2015 | 1.48 | 1.26 | 1.09 |
| 2016 | -0.95 | -1.85 | -2.07 |
| 2017 | 0.51 | 0.84 | 0.64 |
| 2018 | 0.97 | 1.01 | 0.82 |
| 2019 | -0.27 | -0.29 | -0.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.47 | 0.16 |
