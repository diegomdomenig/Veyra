# dx_jev_news_drift_short__hl4_z

Short side of NW1: min(0, exponentially decayed Jev news flow with half-life hl), the flow being (P(up) - P(down)) x materiality over articles known at t (confidence >= 0.8, earnings and price-commentary categories dropped) (catalogue section 4, interaction 2) [hl=4, z].

Family D, catalogue idea NW1x4.2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year | 0.23% / -0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.00 | 0.15 | -0.00 | 0.03 | -0.15 | 0.60 | 0.00 | 0.29 | -0.00 | -0.22 | -0.23 | -0.15 | -0.18 | 0.16 | 0.47 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.68 | -1.42% | 2.74% | 21.8% |
| 2 | -0.66 | 0.26 | -1.39% | 1.69% | 13.4% |
| 5 | -0.54 | 0.17 | -1.11% | 1.20% | 9.5% |
| 10 | -0.43 | 0.12 | -0.89% | 0.89% | 7.1% |
| 20 | -0.33 | 0.09 | -0.71% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | -0.00 | 0.03 | 0.03 | 0.10 | 0.07 | 0.10 | 0.04 | 0.09 | 0.03 | 0.01 | 0.02 | 0.02 | 0.06 | -0.02 | -0.01 | 0.02 | 0.01 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.64 | 0.10 | -0.35 |
| 2013 | -0.03 | -0.57 | -1.02 |
| 2014 | 0.09 | 0.56 | 0.10 |
| 2015 | 0.26 | 1.75 | 1.34 |
| 2016 | -0.07 | -1.09 | -1.45 |
| 2017 | 0.48 | 1.33 | 0.83 |
| 2018 | 0.35 | -0.63 | -1.03 |
| 2019 | 0.12 | -0.26 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.05 | 0.16 |
