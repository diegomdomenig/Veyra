# dx_jev_news_drift_short__hl1_z

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=1, z].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 7.0% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year | 0.31% / -0.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.02 | 0.12 | 0.00 | 0.02 | -0.17 | 0.54 | 0.04 | 0.26 | -0.03 | -0.19 | -0.22 | -0.13 | -0.18 | 0.15 | 0.41 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 1.17 | -2.55% | 5.91% | 46.9% |
| 2 | -0.91 | 0.46 | -2.27% | 3.15% | 25.0% |
| 5 | -0.73 | 0.25 | -1.63% | 1.93% | 15.4% |
| 10 | -0.54 | 0.17 | -1.18% | 1.29% | 10.3% |
| 20 | -0.39 | 0.12 | -0.86% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.02 | -0.18 | -0.09 | -0.02 | 0.07 | -0.04 | -0.02 | -0.08 | 0.15 | 0.03 | 0.03 | -0.05 | -0.11 | -0.11 | -0.27 | -0.28 | -0.19 | -0.13 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.66 | 0.03 | -0.51 |
| 2013 | -0.24 | -0.34 | -0.87 |
| 2014 | 0.20 | 0.27 | -0.29 |
| 2015 | -0.22 | 2.05 | 1.55 |
| 2016 | -0.08 | -0.82 | -1.25 |
| 2017 | 0.03 | 1.10 | 0.49 |
| 2018 | 0.24 | -0.93 | -1.43 |
| 2019 | -0.12 | -0.06 | -0.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.22 | -0.02 |
