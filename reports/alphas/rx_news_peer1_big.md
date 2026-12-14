# rx_news_peer1_big

News co-mention graph (24m, <=3 tickers, top 10): peers' mean 1-day return where it exceeds the name's 63-day volatility, zero otherwise (big peer moves propagate).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **-1.52** |
| Sharpe, net, traded one session later | -1.80 |
| Sharpe, net of the cost model ($100M) | -2.15 |
| annual return, net of 5 bps | -2.15% |
| daily turnover | 20.6% |
| cost-model cost a year | 3.50% |
| long leg / short leg excess return a year | -0.08% / 0.78% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | -0.01 | 0.01 | 0.05 | -0.03 | 0.12 | 0.27 | 0.12 | 0.01 | -0.05 | -0.08 | -0.12 | -0.10 | -0.03 | 0.12 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.23 | 1.08 | -17.78% | 19.41% | 154.1% |
| 2 | -4.78 | 1.07 | -6.67% | 7.91% | 62.8% |
| 5 | -3.15 | 0.64 | -4.39% | 5.03% | 39.9% |
| 10 | -2.28 | 0.48 | -3.16% | 3.57% | 28.3% |
| 20 | -1.52 | 0.49 | -2.15% | 2.59% | 20.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.22 | 0.05 | -0.17 | -0.05 | 0.02 | -0.14 | -0.08 | -0.34 | 0.05 | -0.21 | 0.13 | -0.30 | -0.23 | -0.19 | 0.07 | 0.05 | 0.04 | -0.06 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.83 | 0.43 | -1.92 |
| 2013 | -0.17 | 1.16 | -0.93 |
| 2014 | 0.07 | 0.82 | -1.05 |
| 2015 | 0.65 | 0.78 | -0.88 |
| 2016 | 0.26 | 0.12 | -1.93 |
| 2017 | 0.61 | 0.22 | -2.12 |
| 2018 | 0.10 | 1.42 | -0.52 |
| 2019 | -0.14 | -1.24 | -3.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.15 | 0.46 |
