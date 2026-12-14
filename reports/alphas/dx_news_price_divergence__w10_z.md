# dx_news_price_divergence__w10_z

News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 flow) minus the rank of the w-session market-model residual return [w=10, z].

Family D, catalogue idea NW5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.29 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 12.0% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year | 0.68% / 0.95% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.31 | 0.09 | -0.14 | -0.03 | 0.12 | -0.22 | -0.39 | -0.05 | -0.16 | 0.07 | 0.16 | 0.07 | 0.14 | -0.05 | 0.28 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.93 | -3.54% | 5.32% | 42.2% |
| 2 | -0.52 | 0.86 | -1.14% | 2.76% | 21.9% |
| 5 | -0.15 | 0.86 | -0.33% | 2.00% | 15.9% |
| 10 | -0.06 | 0.70 | -0.14% | 1.51% | 12.0% |
| 20 | -0.10 | 0.47 | -0.24% | 1.13% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.22 | 0.29 | 0.27 | 0.20 | 0.18 | 0.17 | 0.17 | 0.14 | 0.14 | 0.17 | 0.15 | -0.01 | -0.06 | -0.04 | 0.06 | 0.08 | 0.01 | 0.01 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 2.53 | 1.62 |
| 2013 | 0.74 | 0.98 | 0.00 |
| 2014 | 0.46 | -1.02 | -1.70 |
| 2015 | 0.47 | -0.07 | -0.74 |
| 2016 | 0.46 | 1.30 | 0.66 |
| 2017 | 0.84 | 0.95 | 0.01 |
| 2018 | 0.53 | -0.35 | -1.11 |
| 2019 | 0.28 | 1.89 | 1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.32 | 0.79 |
