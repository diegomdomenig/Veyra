# dx_buyback_intensity_infreq__q24_z

Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO [q=24, z].

Family D, catalogue idea CA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **0.33** |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.92% / 0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.16 | 0.07 | -0.02 | -0.09 | -0.26 | 0.01 | -0.17 | 0.03 | 0.10 | 0.17 | 0.37 | 0.18 | -0.14 | 0.22 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.69 | 0.48% | 0.52% | 4.1% |
| 2 | 0.33 | 0.69 | 0.59% | 0.39% | 3.1% |
| 5 | 0.30 | 0.63 | 0.53% | 0.35% | 2.8% |
| 10 | 0.26 | 0.58 | 0.46% | 0.32% | 2.6% |
| 20 | 0.22 | 0.53 | 0.39% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.06 | 0.08 | 0.10 | 0.08 | 0.10 | 0.10 | 0.13 | 0.11 | 0.11 | 0.12 | 0.13 | 0.15 | 0.13 | 0.12 | 0.12 | 0.13 | 0.12 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | -0.00 | -0.38 |
| 2013 | 0.00 | 2.81 | 2.39 |
| 2014 | 0.27 | -0.27 | -0.68 |
| 2015 | -1.04 | -1.92 | -2.26 |
| 2016 | 0.30 | 2.81 | 2.49 |
| 2017 | -0.02 | 0.48 | 0.09 |
| 2018 | 0.64 | 0.24 | -0.10 |
| 2019 | 0.33 | 1.36 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.05 | -0.02 |
