# dx_jev_news_drift_short__hl1_rank

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=1, rank].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year | 0.06% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.04 | 0.17 | 0.00 | 0.01 | -0.07 | 0.59 | -0.06 | 0.32 | 0.01 | -0.23 | -0.20 | -0.24 | -0.19 | 0.14 | 0.44 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.30 | -1.06% | 1.19% | 9.4% |
| 2 | -0.76 | 0.08 | -0.97% | 0.82% | 6.5% |
| 5 | -0.68 | 0.02 | -0.89% | 0.66% | 5.3% |
| 10 | -0.60 | -0.01 | -0.82% | 0.56% | 4.4% |
| 20 | -0.55 | -0.05 | -0.79% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.18 | 0.24 | 0.23 | 0.22 | 0.19 | 0.21 | 0.20 | 0.18 | 0.18 | 0.20 | 0.18 | 0.18 | 0.14 | 0.09 | 0.12 | 0.10 | 0.10 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 0.35 | -0.19 |
| 2013 | 0.24 | -0.76 | -1.30 |
| 2014 | 0.25 | 0.78 | 0.16 |
| 2015 | 0.76 | 1.80 | 1.31 |
| 2016 | -0.19 | -2.26 | -2.69 |
| 2017 | 0.44 | 1.50 | 0.99 |
| 2018 | 0.17 | -0.52 | -1.00 |
| 2019 | 0.10 | -0.66 | -1.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.21 | 0.35 |
