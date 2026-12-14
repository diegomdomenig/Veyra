# dx_short_news_day__w42_z

Minus the linearly decayed 42-session mean of abnormal SVR on days with firm-specific Benzinga news (<= 3 tickers), 0 on other days [w=42, z].

Family D, catalogue idea S4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | 0.23% / 0.15% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.18 | -0.14 | 0.10 | -0.01 | -0.04 | 0.09 | 0.02 | 0.06 | 0.14 | -0.03 | -0.01 | 0.03 | 0.03 | 0.01 | 0.08 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.28 | -1.55% | 1.70% | 13.5% |
| 2 | -0.69 | 0.30 | -0.96% | 1.12% | 8.9% |
| 5 | -0.50 | 0.34 | -0.68% | 0.90% | 7.1% |
| 10 | -0.42 | 0.31 | -0.58% | 0.75% | 5.9% |
| 20 | -0.35 | 0.28 | -0.48% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.15 | 0.14 | 0.15 | 0.18 | 0.17 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.12 | 0.13 | 0.13 | 0.12 | 0.14 | 0.13 | 0.11 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 1.37 | 0.69 |
| 2013 | 0.31 | 0.14 | -0.52 |
| 2014 | 0.75 | -0.21 | -0.90 |
| 2015 | -0.03 | 0.18 | -0.44 |
| 2016 | -0.07 | 1.19 | 0.64 |
| 2017 | 0.09 | 0.73 | 0.08 |
| 2018 | -0.18 | -0.83 | -1.44 |
| 2019 | -0.01 | -0.35 | -0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.17 | -0.05 |
