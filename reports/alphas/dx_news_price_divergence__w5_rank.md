# dx_news_price_divergence__w5_rank

News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 flow) minus the rank of the w-session market-model residual return [w=5, rank].

Family D, catalogue idea NW5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 13.3% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year | 0.58% / 0.95% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.33 | 0.07 | -0.13 | -0.03 | 0.10 | -0.40 | -0.43 | -0.13 | -0.16 | 0.13 | 0.22 | 0.14 | 0.19 | -0.08 | 0.43 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.52 | 1.00 | -5.62% | 7.60% | 60.4% |
| 2 | -1.03 | 0.90 | -2.41% | 4.25% | 33.7% |
| 5 | -0.44 | 0.92 | -1.05% | 3.02% | 24.0% |
| 10 | -0.18 | 0.82 | -0.45% | 2.26% | 17.9% |
| 20 | -0.15 | 0.56 | -0.40% | 1.67% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.11 | 0.13 | 0.20 | 0.20 | 0.19 | 0.13 | 0.16 | 0.05 | 0.06 | 0.02 | -0.09 | -0.07 | -0.05 | -0.07 | 0.07 | 0.20 | 0.03 | -0.07 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | 2.89 | 2.07 |
| 2013 | 0.98 | 1.23 | 0.27 |
| 2014 | 0.54 | -1.11 | -1.74 |
| 2015 | 1.02 | -0.65 | -1.24 |
| 2016 | 0.19 | 1.35 | 0.68 |
| 2017 | 0.66 | 0.82 | -0.01 |
| 2018 | 0.55 | -0.58 | -1.24 |
| 2019 | -0.18 | 1.45 | 0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.38 | 1.05 |
