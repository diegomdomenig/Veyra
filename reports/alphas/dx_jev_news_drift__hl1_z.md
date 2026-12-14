# dx_jev_news_drift__hl1_z

Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction confidence >= 0.8; earnings and price-commentary categories dropped), exponentially decayed with half-life hl sessions [hl=1, z].

Family D, catalogue idea NW1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.65 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year | 0.44% / -0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.05 | 0.13 | 0.01 | 0.07 | -0.07 | 0.61 | 0.07 | 0.29 | 0.01 | -0.22 | -0.25 | -0.22 | -0.22 | 0.15 | 0.46 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 1.30 | -3.87% | 7.47% | 59.3% |
| 2 | -1.07 | 0.61 | -2.64% | 3.89% | 30.9% |
| 5 | -0.88 | 0.26 | -2.01% | 2.35% | 18.6% |
| 10 | -0.65 | 0.14 | -1.47% | 1.53% | 12.2% |
| 20 | -0.39 | 0.15 | -0.90% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | 0.00 | -0.07 | -0.01 | 0.09 | 0.09 | 0.01 | -0.06 | -0.06 | 0.08 | 0.02 | 0.10 | 0.04 | -0.02 | -0.01 | -0.26 | -0.13 | -0.17 | -0.13 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.51 | -0.10 | -0.70 |
| 2013 | -0.49 | 0.20 | -0.35 |
| 2014 | -0.14 | 0.37 | -0.30 |
| 2015 | -0.04 | 1.84 | 1.32 |
| 2016 | 0.30 | -0.83 | -1.29 |
| 2017 | -0.38 | 0.59 | -0.10 |
| 2018 | -0.40 | -0.41 | -0.94 |
| 2019 | -0.34 | -0.17 | -0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.26 | -0.06 |
