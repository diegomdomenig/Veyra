# rx_news_rev1_nonews

News co-mention graph (24m, <=3 tickers, top 10): minus the 1-day peer spread, only on sessions without an article naming the stock (moves without news revert).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 2.79 |
| IC t-stat (Newey-West, 10 lags) | 6.18 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.92 |
| Sharpe, gross, best half-life | 1.06 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 22.5% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year | 0.78% / 1.42% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 72% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.26 | 0.05 | -0.11 | -0.05 | 0.14 | -0.44 | -0.38 | -0.17 | -0.14 | 0.13 | 0.21 | 0.10 | 0.21 | -0.08 | 0.40 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.79 | 1.92 | -15.05% | 18.08% | 143.5% |
| 2 | -2.55 | 2.04 | -4.39% | 7.65% | 60.7% |
| 5 | -1.23 | 1.86 | -2.20% | 5.26% | 41.7% |
| 10 | -0.67 | 1.51 | -1.27% | 3.85% | 30.6% |
| 20 | -0.43 | 1.06 | -0.89% | 2.84% | 22.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.16 | 0.10 | 0.09 | -0.08 | -0.04 | 0.14 | 0.08 | -0.10 | -0.06 | -0.02 | 0.12 | -0.05 | -0.02 | -0.11 | -0.10 | 0.08 | 0.10 | 0.04 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.67 | 2.29 | 0.62 |
| 2013 | 1.00 | 2.74 | 0.88 |
| 2014 | 1.42 | -0.64 | -2.09 |
| 2015 | 1.25 | -0.26 | -1.55 |
| 2016 | 1.04 | 2.48 | 0.95 |
| 2017 | 0.45 | 0.58 | -0.98 |
| 2018 | 0.52 | 0.44 | -0.84 |
| 2019 | 0.77 | 1.50 | 0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.85 | 1.43 |
