# dx_jev_news_drift__hl2_z

Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction confidence >= 0.8; earnings and price-commentary categories dropped), exponentially decayed with half-life hl sessions [hl=2, z].

Family D, catalogue idea NW1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year | 0.45% / -0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.06 | 0.14 | 0.01 | 0.06 | -0.07 | 0.63 | 0.05 | 0.29 | 0.02 | -0.23 | -0.25 | -0.22 | -0.22 | 0.16 | 0.48 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 1.03 | -2.62% | 5.06% | 40.2% |
| 2 | -0.96 | 0.40 | -2.22% | 2.89% | 22.9% |
| 5 | -0.79 | 0.16 | -1.76% | 1.86% | 14.8% |
| 10 | -0.59 | 0.10 | -1.30% | 1.27% | 10.1% |
| 20 | -0.35 | 0.14 | -0.80% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.03 | 0.02 | 0.09 | 0.11 | 0.11 | 0.07 | 0.03 | 0.02 | 0.08 | 0.07 | 0.09 | 0.03 | -0.02 | -0.05 | -0.23 | -0.12 | -0.15 | -0.16 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.60 | -0.09 | -0.63 |
| 2013 | -0.26 | 0.10 | -0.39 |
| 2014 | -0.10 | 0.43 | -0.15 |
| 2015 | 0.31 | 1.76 | 1.29 |
| 2016 | 0.20 | -0.97 | -1.38 |
| 2017 | -0.17 | 0.67 | 0.06 |
| 2018 | -0.16 | -0.22 | -0.69 |
| 2019 | 0.01 | -0.25 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.08 | 0.10 |
