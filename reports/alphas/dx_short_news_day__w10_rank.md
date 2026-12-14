# dx_short_news_day__w10_rank

Minus the linearly decayed 10-session mean of abnormal SVR on days with firm-specific Benzinga news (<= 3 tickers), 0 on other days [w=10, rank].

Family D, catalogue idea S4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.82** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 8.7% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year | 0.24% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.18 | -0.14 | 0.10 | -0.03 | -0.04 | 0.08 | -0.02 | 0.10 | 0.13 | -0.04 | 0.00 | 0.02 | 0.06 | -0.02 | 0.08 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.08 | -3.54% | 3.39% | 26.9% |
| 2 | -2.08 | 0.06 | -2.54% | 2.36% | 18.7% |
| 5 | -1.46 | 0.23 | -1.79% | 1.82% | 14.5% |
| 10 | -1.06 | 0.30 | -1.31% | 1.42% | 11.3% |
| 20 | -0.82 | 0.24 | -1.04% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.06 | -0.03 | 0.02 | 0.05 | 0.09 | 0.12 | 0.11 | 0.09 | 0.07 | 0.14 | 0.10 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.11 | 0.09 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | 0.95 | -0.16 |
| 2013 | 0.45 | 0.90 | -0.28 |
| 2014 | 0.21 | -0.02 | -1.23 |
| 2015 | -0.43 | -0.77 | -1.82 |
| 2016 | -0.05 | 0.68 | -0.22 |
| 2017 | 0.02 | 0.21 | -0.90 |
| 2018 | -0.16 | 0.28 | -0.70 |
| 2019 | -0.04 | -0.34 | -1.35 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.02 | -0.15 |
