# dx_short_news_day__w21_z

Minus the linearly decayed 21-session mean of abnormal SVR on days with firm-specific Benzinga news (<= 3 tickers), 0 on other days [w=21, z].

Family D, catalogue idea S4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 6.3% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year | 0.23% / 0.16% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.18 | -0.13 | 0.10 | -0.02 | -0.04 | 0.08 | 0.01 | 0.07 | 0.14 | -0.03 | -0.00 | 0.02 | 0.04 | -0.02 | 0.07 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.02 | -2.87% | 2.65% | 21.1% |
| 2 | -1.28 | 0.08 | -1.83% | 1.69% | 13.4% |
| 5 | -0.87 | 0.23 | -1.22% | 1.29% | 10.2% |
| 10 | -0.62 | 0.29 | -0.87% | 1.01% | 8.0% |
| 20 | -0.47 | 0.28 | -0.66% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.06 | 0.07 | 0.11 | 0.13 | 0.15 | 0.11 | 0.11 | 0.13 | 0.14 | 0.14 | 0.14 | 0.15 | 0.16 | 0.15 | 0.16 | 0.17 | 0.14 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | 1.37 | 0.57 |
| 2013 | 0.36 | 0.09 | -0.68 |
| 2014 | 0.63 | 0.26 | -0.57 |
| 2015 | -0.21 | 0.14 | -0.61 |
| 2016 | -0.18 | 0.79 | 0.14 |
| 2017 | -0.17 | 0.46 | -0.32 |
| 2018 | -0.22 | -0.35 | -1.06 |
| 2019 | -0.02 | -0.51 | -1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.01 | -0.10 |
