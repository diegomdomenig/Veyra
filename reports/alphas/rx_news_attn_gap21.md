# rx_news_attn_gap21

News co-mention graph (24m, <=3 tickers, top 10): peers' mean log 21-day article count minus the name's own (peers in the news, the name not).

Family B, catalogue idea B7,B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 4.84 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.16% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.00 | 0.07 | 0.08 | 0.04 | -0.10 | 0.29 | 0.03 | 0.25 | -0.13 | -0.11 | -0.22 | -0.05 | -0.29 | 0.07 | 0.23 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | 0.49 | -1.78% | 2.17% | 17.2% |
| 2 | -0.70 | 0.45 | -0.86% | 1.15% | 9.2% |
| 5 | -0.40 | 0.49 | -0.50% | 0.86% | 6.8% |
| 10 | -0.24 | 0.46 | -0.31% | 0.66% | 5.2% |
| 20 | -0.15 | 0.39 | -0.21% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.31 | 0.34 | 0.31 | 0.30 | 0.30 | 0.31 | 0.29 | 0.28 | 0.29 | 0.28 | 0.23 | 0.25 | 0.25 | 0.25 | 0.21 | 0.19 | 0.19 | 0.15 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | 0.79 | 0.24 |
| 2013 | 0.12 | -0.86 | -1.43 |
| 2014 | 0.17 | 0.37 | -0.19 |
| 2015 | 0.49 | 1.56 | 1.07 |
| 2016 | 0.62 | -1.17 | -1.68 |
| 2017 | 0.78 | 1.02 | 0.47 |
| 2018 | 0.24 | -0.16 | -0.74 |
| 2019 | 0.18 | 1.49 | 0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.32 | 0.49 |
