# dx_news_price_divergence__w20_z

News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 flow) minus the rank of the w-session market-model residual return [w=20, z].

Family D, catalogue idea NW5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, best half-life | 0.85 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 10.5% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year | 0.73% / 1.08% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.30 | 0.10 | -0.13 | -0.04 | 0.12 | -0.15 | -0.34 | -0.02 | -0.16 | 0.05 | 0.13 | 0.05 | 0.12 | -0.04 | 0.22 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 1.05 | -1.59% | 3.61% | 28.6% |
| 2 | 0.08 | 1.04 | 0.17% | 1.80% | 14.2% |
| 5 | 0.11 | 0.85 | 0.24% | 1.32% | 10.5% |
| 10 | -0.00 | 0.58 | -0.01% | 1.04% | 8.2% |
| 20 | -0.12 | 0.34 | -0.27% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.36 | 0.32 | 0.23 | 0.21 | 0.30 | 0.26 | 0.20 | 0.18 | 0.15 | 0.12 | 0.06 | 0.03 | 0.02 | -0.05 | -0.03 | -0.03 | -0.07 | -0.08 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 2.43 | 1.54 |
| 2013 | 0.74 | 1.33 | 0.35 |
| 2014 | 0.11 | -1.49 | -2.15 |
| 2015 | 0.32 | 0.60 | -0.04 |
| 2016 | 0.76 | 1.06 | 0.47 |
| 2017 | 0.51 | 1.42 | 0.49 |
| 2018 | -0.07 | -0.41 | -1.17 |
| 2019 | 1.00 | 2.48 | 1.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.32 | 0.63 |
