# dx_news_price_divergence__w20_rank

News the price ignored: rank of the w-session sum of Jev direction x materiality (NW1 flow) minus the rank of the w-session market-model residual return [w=20, rank].

Family D, catalogue idea NW5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.23 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **0.15** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 10.3% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year | 0.92% / 0.93% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.31 | 0.09 | -0.13 | -0.04 | 0.12 | -0.16 | -0.35 | -0.03 | -0.16 | 0.05 | 0.14 | 0.06 | 0.12 | -0.04 | 0.23 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 1.13 | -1.48% | 3.51% | 27.8% |
| 2 | 0.10 | 1.10 | 0.21% | 1.75% | 13.9% |
| 5 | 0.15 | 0.91 | 0.30% | 1.30% | 10.3% |
| 10 | 0.04 | 0.65 | 0.08% | 1.04% | 8.2% |
| 20 | -0.09 | 0.39 | -0.19% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.36 | 0.31 | 0.22 | 0.19 | 0.29 | 0.24 | 0.19 | 0.16 | 0.15 | 0.13 | 0.06 | 0.02 | 0.02 | -0.04 | -0.01 | -0.02 | -0.06 | -0.07 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 2.46 | 1.54 |
| 2013 | 0.77 | 1.50 | 0.47 |
| 2014 | 0.10 | -1.37 | -2.06 |
| 2015 | 0.33 | 0.58 | -0.09 |
| 2016 | 0.78 | 1.17 | 0.53 |
| 2017 | 0.56 | 1.50 | 0.55 |
| 2018 | -0.08 | -0.45 | -1.22 |
| 2019 | 1.05 | 2.54 | 1.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.34 | 0.62 |
