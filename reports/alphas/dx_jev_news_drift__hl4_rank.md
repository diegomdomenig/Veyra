# dx_jev_news_drift__hl4_rank

Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction confidence >= 0.8; earnings and price-commentary categories dropped), exponentially decayed with half-life hl sessions [hl=4, rank].

Family D, catalogue idea NW1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 0.10% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | 0.17 | -0.01 | 0.02 | -0.01 | 0.64 | -0.04 | 0.32 | 0.03 | -0.24 | -0.25 | -0.27 | -0.22 | 0.15 | 0.51 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.30 | -0.99% | 1.17% | 9.3% |
| 2 | -0.74 | -0.00 | -1.08% | 0.82% | 6.5% |
| 5 | -0.66 | -0.03 | -0.98% | 0.68% | 5.4% |
| 10 | -0.55 | -0.01 | -0.85% | 0.58% | 4.6% |
| 20 | -0.43 | 0.01 | -0.71% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.23 | 0.20 | 0.22 | 0.20 | 0.20 | 0.21 | 0.20 | 0.22 | 0.20 | 0.24 | 0.27 | 0.25 | 0.24 | 0.24 | 0.19 | 0.19 | 0.17 | 0.17 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | -0.07 | -0.58 |
| 2013 | 0.36 | -0.42 | -0.89 |
| 2014 | 0.23 | 0.89 | 0.32 |
| 2015 | 0.88 | 1.76 | 1.31 |
| 2016 | -0.06 | -1.64 | -2.02 |
| 2017 | 0.28 | 1.09 | 0.61 |
| 2018 | 0.21 | -0.08 | -0.52 |
| 2019 | 0.18 | -0.70 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.32 | 0.37 |
