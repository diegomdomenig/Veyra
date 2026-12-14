# dx_jev_news_drift_short__hl2_z

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=2, z].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year | 0.32% / -0.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.02 | 0.14 | 0.00 | 0.03 | -0.16 | 0.57 | 0.02 | 0.27 | -0.02 | -0.20 | -0.22 | -0.14 | -0.18 | 0.16 | 0.43 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.93 | -1.97% | 4.26% | 33.8% |
| 2 | -0.78 | 0.35 | -1.83% | 2.40% | 19.1% |
| 5 | -0.61 | 0.23 | -1.32% | 1.57% | 12.5% |
| 10 | -0.46 | 0.17 | -0.98% | 1.10% | 8.8% |
| 20 | -0.34 | 0.13 | -0.74% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.02 | -0.08 | -0.02 | -0.01 | 0.09 | 0.03 | 0.07 | 0.01 | 0.13 | 0.05 | 0.00 | -0.06 | -0.10 | -0.08 | -0.18 | -0.19 | -0.14 | -0.11 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.72 | 0.13 | -0.37 |
| 2013 | -0.18 | -0.39 | -0.87 |
| 2014 | 0.17 | 0.37 | -0.14 |
| 2015 | 0.07 | 1.96 | 1.50 |
| 2016 | -0.10 | -0.92 | -1.31 |
| 2017 | 0.32 | 1.18 | 0.62 |
| 2018 | 0.26 | -0.75 | -1.20 |
| 2019 | 0.01 | -0.15 | -0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.12 | 0.06 |
