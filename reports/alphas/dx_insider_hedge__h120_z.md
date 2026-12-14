# dx_insider_hedge__h120_z

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=120, z].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0073 |
| IC information ratio, annualised | -1.18 |
| IC t-stat (Newey-West, 10 lags) | -1.66 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.39% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 15% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.02 | 0.02 | -0.01 | -0.07 | 0.01 | 0.06 | -0.03 | 0.01 | 0.00 | -0.01 | 0.07 | -0.02 | -0.01 | 0.02 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.34 | -0.74% | 0.18% | 1.4% |
| 2 | -0.16 | 0.00 | -0.58% | 0.35% | 2.8% |
| 5 | -0.15 | 0.02 | -0.52% | 0.34% | 2.7% |
| 10 | -0.13 | 0.04 | -0.45% | 0.33% | 2.6% |
| 20 | -0.12 | 0.05 | -0.42% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.73 | -0.59 | -0.60 | -0.72 | -0.72 | -0.63 | -0.68 | -0.50 | -0.45 | -0.44 | -0.51 | -0.51 | -0.58 | -0.58 | -0.62 | -0.43 | -0.45 | -0.16 | -0.02 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.78 | -0.03 | -0.19 |
| 2013 | nan | 0.39 | 0.24 |
| 2014 | nan | -0.59 | -0.75 |
| 2015 | -17.42 | -0.11 | -0.27 |
| 2016 | nan | 1.17 | 1.00 |
| 2017 | -1.74 | -0.07 | -0.27 |
| 2018 | -1.55 | -0.04 | -0.24 |
| 2019 | -0.41 | -0.29 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.08 | -0.58 | -0.56 |
