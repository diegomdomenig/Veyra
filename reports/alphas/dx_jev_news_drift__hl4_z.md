# dx_jev_news_drift__hl4_z

Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction confidence >= 0.8; earnings and price-commentary categories dropped), exponentially decayed with half-life hl sessions [hl=4, z].

Family D, catalogue idea NW1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.46% / -0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.06 | 0.15 | 0.00 | 0.06 | -0.07 | 0.65 | 0.03 | 0.30 | 0.04 | -0.23 | -0.25 | -0.23 | -0.22 | 0.16 | 0.50 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.80 | -1.75% | 3.41% | 27.0% |
| 2 | -0.76 | 0.27 | -1.68% | 2.03% | 16.1% |
| 5 | -0.65 | 0.11 | -1.42% | 1.40% | 11.1% |
| 10 | -0.49 | 0.08 | -1.07% | 1.01% | 8.0% |
| 20 | -0.29 | 0.13 | -0.66% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.10 | 0.09 | 0.13 | 0.10 | 0.12 | 0.12 | 0.09 | 0.06 | 0.09 | 0.07 | 0.05 | 0.02 | -0.00 | -0.01 | -0.10 | -0.02 | -0.05 | -0.07 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.42 | 0.06 | -0.41 |
| 2013 | -0.13 | -0.01 | -0.44 |
| 2014 | 0.03 | 0.53 | 0.03 |
| 2015 | 0.54 | 1.60 | 1.20 |
| 2016 | 0.15 | -1.09 | -1.45 |
| 2017 | -0.04 | 0.79 | 0.28 |
| 2018 | 0.15 | -0.07 | -0.49 |
| 2019 | 0.10 | -0.35 | -0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.06 | 0.26 |
