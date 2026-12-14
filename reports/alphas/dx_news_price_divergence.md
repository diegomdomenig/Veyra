# dx_news_price_divergence

News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 flow) minus the rank of the w-session market-model residual return [w=10, rank].

Family D, catalogue idea NW5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 12.3% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year | 0.85% / 0.93% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.32 | 0.08 | -0.14 | -0.03 | 0.11 | -0.24 | -0.39 | -0.07 | -0.16 | 0.08 | 0.17 | 0.09 | 0.15 | -0.05 | 0.29 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 1.02 | -3.32% | 5.21% | 41.4% |
| 2 | -0.47 | 0.94 | -0.99% | 2.73% | 21.6% |
| 5 | -0.10 | 0.93 | -0.22% | 2.01% | 15.9% |
| 10 | -0.01 | 0.77 | -0.02% | 1.54% | 12.3% |
| 20 | -0.06 | 0.52 | -0.14% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.21 | 0.29 | 0.26 | 0.20 | 0.18 | 0.16 | 0.16 | 0.13 | 0.13 | 0.18 | 0.15 | -0.01 | -0.06 | -0.03 | 0.07 | 0.08 | 0.01 | 0.02 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 2.67 | 1.74 |
| 2013 | 0.78 | 1.21 | 0.19 |
| 2014 | 0.45 | -0.97 | -1.67 |
| 2015 | 0.48 | -0.13 | -0.80 |
| 2016 | 0.44 | 1.47 | 0.79 |
| 2017 | 0.87 | 1.03 | 0.08 |
| 2018 | 0.53 | -0.36 | -1.12 |
| 2019 | 0.29 | 1.93 | 1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.32 | 0.80 |
