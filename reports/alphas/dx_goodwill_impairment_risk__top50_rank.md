# dx_goodwill_impairment_risk__top50_rank

Impairments waiting to happen: minus pct(goodwill / assets) x pct(-operating ROA) among names in the top `top`% of book-to-price (0 elsewhere) [top=50, rank].

Family D, catalogue idea EV5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.29** |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.92% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.19 | -0.06 | 0.05 | 0.15 | 0.60 | 0.03 | 0.43 | 0.00 | -0.25 | -0.52 | -0.31 | -0.35 | 0.16 | 0.67 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.44 | 0.14% | 0.55% | 4.4% |
| 2 | 0.23 | 0.50 | 0.50% | 0.34% | 2.7% |
| 5 | 0.28 | 0.52 | 0.60% | 0.29% | 2.3% |
| 10 | 0.29 | 0.53 | 0.63% | 0.26% | 2.1% |
| 20 | 0.27 | 0.50 | 0.59% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.47 | 0.47 | 0.48 | 0.46 | 0.46 | 0.47 | 0.46 | 0.45 | 0.45 | 0.47 | 0.46 | 0.48 | 0.49 | 0.47 | 0.47 | 0.46 | 0.48 | 0.47 | 0.48 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.76 | 0.76 | 0.49 |
| 2013 | -0.38 | -1.07 | -1.38 |
| 2014 | -0.02 | 0.88 | 0.57 |
| 2015 | 1.08 | 1.32 | 1.09 |
| 2016 | -0.42 | -1.01 | -1.23 |
| 2017 | 1.00 | 1.98 | 1.72 |
| 2018 | 1.02 | 1.92 | 1.71 |
| 2019 | 0.57 | -0.36 | -0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.52 | 0.51 |
