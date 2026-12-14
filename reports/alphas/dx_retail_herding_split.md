# dx_retail_herding_split

Minus the W-session sum of retail herding: z(retail share of volume vs 63-session norm) x positive retail imbalance x up day, all to 15:30 [W=5, rank].

Family D, catalogue idea M5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 11.2% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year | 0.40% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | -0.06 | 0.06 | 0.07 | -0.01 | 0.05 | 0.05 | 0.09 | -0.02 | -0.04 | -0.05 | -0.05 | -0.07 | -0.00 | 0.03 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.00 | 0.22 | -5.55% | 5.55% | 44.0% |
| 2 | -3.02 | 0.35 | -3.47% | 3.62% | 28.7% |
| 5 | -1.89 | 0.51 | -2.21% | 2.56% | 20.3% |
| 10 | -1.15 | 0.65 | -1.37% | 1.89% | 15.0% |
| 20 | -0.65 | 0.69 | -0.80% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | 0.11 | 0.13 | 0.10 | 0.12 | 0.09 | 0.18 | 0.14 | 0.17 | 0.11 | 0.12 | 0.08 | 0.06 | 0.08 | 0.12 | 0.12 | 0.13 | 0.16 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 1.48 | 0.10 |
| 2013 | 0.05 | -0.87 | -2.30 |
| 2014 | 0.19 | 1.87 | 0.53 |
| 2015 | 0.01 | 1.04 | -0.32 |
| 2016 | 0.07 | 1.41 | 0.10 |
| 2017 | -0.03 | -0.04 | -1.53 |
| 2018 | 0.12 | 0.69 | -0.60 |
| 2019 | 0.45 | -0.10 | -1.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.28 | 0.30 |
