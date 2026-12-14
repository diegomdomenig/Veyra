# dx_short_into_weakness__w5_rank

Minus the 5-session sum of abnormal SVR (z vs own 63 sessions) on days the stock fell against its SIC2 industry (shorting into weakness) [w=5, rank].

Family D, catalogue idea S3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 0.58 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 10.0% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year | 0.85% / -0.05% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.24 | -0.10 | 0.13 | -0.02 | -0.07 | 0.30 | 0.02 | 0.25 | 0.12 | -0.11 | -0.09 | -0.07 | -0.03 | 0.04 | 0.19 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.60 | 1.07 | -4.28% | 5.31% | 42.1% |
| 2 | -1.99 | 0.76 | -2.43% | 3.10% | 24.6% |
| 5 | -1.24 | 0.67 | -1.58% | 2.17% | 17.2% |
| 10 | -0.78 | 0.64 | -1.04% | 1.63% | 13.0% |
| 20 | -0.50 | 0.58 | -0.70% | 1.26% | 10.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.10 | 0.09 | 0.02 | -0.02 | 0.05 | 0.07 | 0.05 | 0.05 | 0.06 | 0.07 | 0.08 | 0.06 | 0.09 | 0.14 | 0.13 | 0.15 | 0.21 | 0.19 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 1.24 | 0.03 |
| 2013 | 0.60 | 1.90 | 0.61 |
| 2014 | 0.54 | 1.73 | 0.45 |
| 2015 | 0.24 | 0.54 | -0.53 |
| 2016 | 0.10 | -0.24 | -1.14 |
| 2017 | 0.38 | 0.64 | -0.41 |
| 2018 | -0.12 | 0.07 | -1.05 |
| 2019 | -0.15 | -0.51 | -1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.26 | 0.07 |
