# rx_news_rev1_attn

News co-mention graph (24m, <=3 tickers, top 10): rank of minus the 1-day peer spread plus rank of the 21-day peer-minus-own attention gap (a slow leg to cut turnover).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 3.40 |
| IC t-stat (Newey-West, 10 lags) | 7.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.89 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | 0.44% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.10 | 0.08 | 0.06 | 0.01 | -0.06 | 0.14 | -0.12 | 0.20 | -0.18 | -0.07 | -0.13 | -0.00 | -0.20 | 0.04 | 0.16 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.51 | 1.89 | -9.75% | 12.33% | 97.9% |
| 2 | -1.62 | 1.59 | -2.07% | 3.86% | 30.6% |
| 5 | -0.57 | 1.28 | -0.70% | 2.01% | 16.0% |
| 10 | -0.23 | 1.00 | -0.28% | 1.25% | 9.9% |
| 20 | -0.12 | 0.73 | -0.14% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.31 | 0.29 | 0.19 | 0.14 | 0.17 | 0.26 | 0.22 | 0.13 | 0.16 | 0.16 | 0.22 | 0.12 | 0.09 | 0.03 | 0.04 | 0.15 | 0.17 | 0.06 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.76 | 1.69 | 0.85 |
| 2013 | 0.74 | -0.39 | -1.27 |
| 2014 | 1.33 | 0.47 | -0.40 |
| 2015 | 1.16 | 1.64 | 0.80 |
| 2016 | 1.06 | -0.61 | -1.37 |
| 2017 | 0.99 | 1.34 | 0.46 |
| 2018 | 0.67 | -0.11 | -0.96 |
| 2019 | 0.58 | 1.85 | 1.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.91 | 1.18 |
