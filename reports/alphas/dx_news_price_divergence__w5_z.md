# dx_news_price_divergence__w5_z

News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 flow) minus the rank of the w-session market-model residual return [w=5, z].

Family D, catalogue idea NW5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.29 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, best half-life | 0.52 |
| **Sharpe, net of 5 bps/side** | **-0.18** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 12.9% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year | 0.43% / 0.95% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.32 | 0.08 | -0.13 | -0.03 | 0.10 | -0.37 | -0.43 | -0.11 | -0.17 | 0.12 | 0.21 | 0.12 | 0.18 | -0.07 | 0.41 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | 0.93 | -5.85% | 7.72% | 61.3% |
| 2 | -1.09 | 0.81 | -2.58% | 4.25% | 33.7% |
| 5 | -0.48 | 0.86 | -1.16% | 2.98% | 23.7% |
| 10 | -0.22 | 0.76 | -0.56% | 2.21% | 17.5% |
| 20 | -0.18 | 0.52 | -0.49% | 1.62% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.11 | 0.12 | 0.20 | 0.21 | 0.18 | 0.12 | 0.16 | 0.05 | 0.06 | 0.02 | -0.10 | -0.06 | -0.05 | -0.07 | 0.06 | 0.19 | 0.03 | -0.07 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.57 | 2.79 | 1.98 |
| 2013 | 0.96 | 1.04 | 0.09 |
| 2014 | 0.54 | -1.13 | -1.75 |
| 2015 | 1.02 | -0.56 | -1.16 |
| 2016 | 0.14 | 1.27 | 0.61 |
| 2017 | 0.66 | 0.69 | -0.13 |
| 2018 | 0.55 | -0.58 | -1.25 |
| 2019 | -0.17 | 1.42 | 0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.36 | 1.04 |
