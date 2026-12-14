# dx_jev_news_drift_short__hl4_rank

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=4, rank].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.06% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.06 | 0.18 | -0.00 | 0.02 | -0.06 | 0.64 | -0.05 | 0.34 | 0.03 | -0.24 | -0.24 | -0.24 | -0.22 | 0.15 | 0.51 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.29 | -0.83% | 0.97% | 7.7% |
| 2 | -0.66 | 0.03 | -0.91% | 0.70% | 5.6% |
| 5 | -0.59 | 0.00 | -0.84% | 0.59% | 4.7% |
| 10 | -0.52 | -0.01 | -0.77% | 0.51% | 4.1% |
| 20 | -0.47 | -0.03 | -0.74% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.25 | 0.23 | 0.26 | 0.24 | 0.25 | 0.24 | 0.24 | 0.24 | 0.23 | 0.25 | 0.27 | 0.26 | 0.26 | 0.24 | 0.21 | 0.20 | 0.19 | 0.18 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | -0.08 | -0.57 |
| 2013 | 0.18 | -0.81 | -1.28 |
| 2014 | 0.32 | 0.84 | 0.29 |
| 2015 | 0.78 | 1.82 | 1.39 |
| 2016 | -0.03 | -1.93 | -2.31 |
| 2017 | 0.52 | 1.55 | 1.09 |
| 2018 | 0.27 | -0.41 | -0.84 |
| 2019 | 0.14 | -0.60 | -0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.30 | 0.38 |
