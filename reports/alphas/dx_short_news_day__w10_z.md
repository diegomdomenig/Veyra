# dx_short_news_day__w10_z

Minus the linearly decayed 10-session mean of abnormal SVR on days with firm-specific Benzinga news (<= 3 tickers), 0 on other days [w=10, z].

Family D, catalogue idea S4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.76** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 8.1% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year | 0.09% / 0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.17 | -0.13 | 0.09 | -0.03 | -0.05 | 0.07 | -0.01 | 0.08 | 0.14 | -0.02 | 0.01 | 0.01 | 0.05 | -0.03 | 0.07 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.07 | -0.07 | -4.83% | 4.47% | 35.5% |
| 2 | -2.07 | -0.15 | -3.11% | 2.64% | 21.0% |
| 5 | -1.44 | 0.00 | -2.10% | 1.86% | 14.7% |
| 10 | -1.03 | 0.10 | -1.47% | 1.37% | 10.8% |
| 20 | -0.76 | 0.12 | -1.09% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.04 | -0.00 | 0.02 | 0.04 | 0.07 | 0.07 | 0.04 | 0.07 | 0.11 | 0.18 | 0.17 | 0.13 | 0.11 | 0.12 | 0.14 | 0.15 | 0.18 | 0.12 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 1.19 | 0.23 |
| 2013 | 0.45 | 0.45 | -0.49 |
| 2014 | 0.42 | 0.39 | -0.63 |
| 2015 | -0.22 | -0.35 | -1.23 |
| 2016 | -0.10 | 0.42 | -0.33 |
| 2017 | -0.22 | -0.08 | -0.99 |
| 2018 | -0.28 | -0.25 | -1.08 |
| 2019 | 0.04 | -0.74 | -1.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.01 | -0.12 |
