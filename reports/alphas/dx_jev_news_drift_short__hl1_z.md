# dx_jev_news_drift_short__hl1_z

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=1, z].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.36 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year | 0.33% / -0.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.02 | 0.12 | 0.00 | 0.03 | -0.17 | 0.54 | 0.04 | 0.26 | -0.03 | -0.19 | -0.22 | -0.13 | -0.17 | 0.15 | 0.41 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 1.24 | -2.61% | 6.38% | 50.6% |
| 2 | -0.81 | 0.55 | -2.09% | 3.25% | 25.8% |
| 5 | -0.66 | 0.30 | -1.52% | 1.97% | 15.6% |
| 10 | -0.51 | 0.20 | -1.12% | 1.31% | 10.4% |
| 20 | -0.37 | 0.13 | -0.84% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.03 | -0.20 | -0.12 | -0.01 | 0.10 | -0.01 | -0.01 | -0.09 | 0.14 | 0.02 | 0.04 | -0.02 | -0.11 | -0.10 | -0.28 | -0.29 | -0.22 | -0.13 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.67 | 0.12 | -0.42 |
| 2013 | -0.26 | -0.35 | -0.88 |
| 2014 | 0.27 | 0.30 | -0.26 |
| 2015 | -0.11 | 2.01 | 1.51 |
| 2016 | -0.04 | -0.78 | -1.20 |
| 2017 | 0.10 | 1.10 | 0.49 |
| 2018 | 0.22 | -0.96 | -1.45 |
| 2019 | -0.10 | -0.05 | -0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.21 | 0.02 |
