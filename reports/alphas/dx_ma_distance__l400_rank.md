# dx_ma_distance__l400_rank

log(short / long moving average of the total-return index), short = long / 10, over 252-session volatility [long MA=400, rank].

Family D, catalogue idea P1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.48 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **0.24** |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 0.95% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.14 | -0.00 | 0.03 | 0.04 | 0.90 | 0.01 | 0.40 | 0.09 | -0.28 | -0.29 | -0.26 | -0.27 | 0.17 | 0.89 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.35 | 0.67% | 0.41% | 3.2% |
| 2 | 0.21 | 0.36 | 0.80% | 0.34% | 2.7% |
| 5 | 0.22 | 0.37 | 0.84% | 0.32% | 2.5% |
| 10 | 0.23 | 0.37 | 0.87% | 0.30% | 2.4% |
| 20 | 0.24 | 0.38 | 0.91% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.97 | 0.97 | 0.97 | 0.97 | 0.98 | 0.98 | 0.99 | 0.98 | 0.97 | 0.98 | 0.99 | 0.99 | 0.99 | 0.98 | 0.98 | 0.99 | 0.98 | 0.98 | 0.98 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.84 | 0.17 | 0.01 |
| 2013 | 0.77 | 0.58 | 0.39 |
| 2014 | 0.85 | 0.32 | 0.11 |
| 2015 | 2.57 | 1.57 | 1.45 |
| 2016 | -0.50 | -1.08 | -1.21 |
| 2017 | 1.20 | 1.40 | 1.24 |
| 2018 | 1.38 | 0.62 | 0.49 |
| 2019 | 0.61 | -0.21 | -0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 1.14 | 1.04 |
