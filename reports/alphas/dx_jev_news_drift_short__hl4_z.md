# dx_jev_news_drift_short__hl4_z

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=4, z].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year | 0.26% / -0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.00 | 0.15 | -0.00 | 0.03 | -0.15 | 0.60 | 0.01 | 0.29 | -0.00 | -0.21 | -0.23 | -0.15 | -0.18 | 0.16 | 0.46 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.67 | -1.51% | 2.88% | 22.8% |
| 2 | -0.65 | 0.26 | -1.40% | 1.72% | 13.7% |
| 5 | -0.52 | 0.18 | -1.09% | 1.21% | 9.6% |
| 10 | -0.40 | 0.14 | -0.85% | 0.90% | 7.1% |
| 20 | -0.31 | 0.11 | -0.68% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | -0.01 | 0.02 | 0.02 | 0.10 | 0.07 | 0.10 | 0.04 | 0.09 | 0.04 | 0.01 | 0.01 | 0.01 | 0.03 | -0.03 | -0.03 | 0.01 | 0.00 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.64 | 0.22 | -0.23 |
| 2013 | -0.05 | -0.59 | -1.03 |
| 2014 | 0.12 | 0.56 | 0.10 |
| 2015 | 0.25 | 1.72 | 1.32 |
| 2016 | -0.07 | -1.04 | -1.40 |
| 2017 | 0.49 | 1.31 | 0.81 |
| 2018 | 0.32 | -0.65 | -1.05 |
| 2019 | 0.08 | -0.24 | -0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.03 | 0.16 |
