# dx_jev_news_drift

Jev news flow: sum of (P(up) - P(down)) x materiality over articles known at t (direction confidence >= 0.8; earnings and price-commentary categories dropped), exponentially decayed with half-life hl sessions [hl=2, rank].

Family D, catalogue idea NW1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | -0.00 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.05% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | 0.17 | -0.01 | 0.02 | -0.01 | 0.61 | -0.04 | 0.31 | 0.03 | -0.23 | -0.23 | -0.28 | -0.20 | 0.15 | 0.47 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.33 | -1.15% | 1.35% | 10.7% |
| 2 | -0.84 | 0.02 | -1.15% | 0.93% | 7.4% |
| 5 | -0.75 | -0.04 | -1.06% | 0.75% | 6.0% |
| 10 | -0.63 | -0.03 | -0.91% | 0.63% | 5.0% |
| 20 | -0.50 | -0.00 | -0.77% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.21 | 0.15 | 0.17 | 0.17 | 0.16 | 0.17 | 0.18 | 0.19 | 0.18 | 0.20 | 0.22 | 0.19 | 0.18 | 0.17 | 0.13 | 0.14 | 0.12 | 0.13 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | -0.00 | -0.56 |
| 2013 | 0.36 | -0.34 | -0.85 |
| 2014 | 0.14 | 0.91 | 0.27 |
| 2015 | 0.89 | 1.78 | 1.29 |
| 2016 | -0.17 | -1.77 | -2.20 |
| 2017 | 0.27 | 1.10 | 0.58 |
| 2018 | 0.13 | -0.16 | -0.65 |
| 2019 | 0.14 | -0.83 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.25 | 0.33 |
