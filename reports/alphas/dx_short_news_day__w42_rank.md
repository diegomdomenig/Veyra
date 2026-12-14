# dx_short_news_day__w42_rank

Minus the linearly decayed 42-session mean of abnormal SVR on days with firm-specific Benzinga news (<= 3 tickers), 0 on other days [w=42, rank].

Family D, catalogue idea S4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.21 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | 0.16% / 0.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.19 | -0.14 | 0.10 | 0.00 | -0.03 | 0.13 | 0.01 | 0.10 | 0.13 | -0.04 | -0.01 | 0.03 | 0.01 | 0.02 | 0.09 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.36 | -1.28% | 1.43% | 11.3% |
| 2 | -0.71 | 0.40 | -0.80% | 1.00% | 8.0% |
| 5 | -0.57 | 0.38 | -0.65% | 0.84% | 6.7% |
| 10 | -0.56 | 0.28 | -0.65% | 0.72% | 5.7% |
| 20 | -0.51 | 0.21 | -0.61% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.15 | 0.15 | 0.17 | 0.18 | 0.17 | 0.14 | 0.13 | 0.13 | 0.12 | 0.10 | 0.09 | 0.11 | 0.10 | 0.10 | 0.11 | 0.11 | 0.09 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | 1.10 | 0.32 |
| 2013 | 0.37 | 0.30 | -0.46 |
| 2014 | 0.70 | -0.34 | -1.13 |
| 2015 | -0.07 | 0.06 | -0.68 |
| 2016 | 0.03 | 1.13 | 0.50 |
| 2017 | 0.09 | 0.94 | 0.18 |
| 2018 | -0.08 | -1.32 | -2.05 |
| 2019 | -0.10 | -0.26 | -0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.15 | -0.02 |
