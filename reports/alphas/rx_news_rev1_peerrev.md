# rx_news_rev1_peerrev

News co-mention graph (24m, <=3 tickers): rank of minus the 1-day peer spread (top 10) plus rank of minus the peers' 21-day industry-relative return (top 5).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.62 |
| IC t-stat (Newey-West, 10 lags) | 6.38 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.60 |
| Sharpe, gross, best half-life | 1.00 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 12.4% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year | 0.76% / 0.86% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.17 | 0.03 | -0.05 | -0.03 | 0.10 | -0.27 | -0.35 | -0.08 | -0.10 | 0.07 | 0.16 | 0.07 | 0.12 | -0.05 | 0.23 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.81 | 1.60 | -9.86% | 12.32% | 97.8% |
| 2 | -1.11 | 1.62 | -1.72% | 3.99% | 31.6% |
| 5 | -0.24 | 1.37 | -0.37% | 2.26% | 17.9% |
| 10 | -0.12 | 1.00 | -0.20% | 1.57% | 12.4% |
| 20 | -0.32 | 0.49 | -0.55% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.34 | 0.26 | 0.27 | 0.17 | 0.16 | 0.26 | 0.17 | 0.11 | 0.05 | 0.07 | 0.15 | -0.00 | -0.04 | -0.17 | -0.17 | 0.00 | 0.01 | -0.06 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 2.10 | 0.77 |
| 2013 | 0.72 | 0.52 | -0.79 |
| 2014 | 1.09 | 0.97 | -0.16 |
| 2015 | 1.01 | 0.07 | -0.95 |
| 2016 | 0.88 | 0.91 | -0.04 |
| 2017 | 0.85 | 2.20 | 0.92 |
| 2018 | 0.64 | 1.00 | -0.09 |
| 2019 | 0.70 | 0.61 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.90 | 0.85 |
