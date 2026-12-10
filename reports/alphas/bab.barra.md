# bab.barra

Minus the 252-session market beta.

Family H, catalogue idea H1,G2; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | 0.25% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.20 | 0.06 | -0.01 | 0.03 | -0.08 | -0.10 | -0.15 | 0.10 | 0.02 | 0.13 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.36 | -0.44% | 0.95% | 7.5% |
| 2 | -0.07 | 0.36 | -0.14% | 0.64% | 5.1% |
| 5 | -0.07 | 0.35 | -0.15% | 0.62% | 4.9% |
| 10 | -0.10 | 0.33 | -0.20% | 0.62% | 4.9% |
| 20 | -0.12 | 0.31 | -0.25% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.25 | 0.24 | 0.25 | 0.28 | 0.27 | 0.26 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.25 | 0.25 | 0.27 | 0.27 | 0.28 | 0.27 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.43 | -0.64 | -1.10 |
| 2013 | -0.02 | -0.27 | -0.82 |
| 2014 | 0.13 | 0.56 | 0.14 |
| 2015 | 1.18 | 0.62 | 0.23 |
| 2016 | -0.23 | 0.91 | 0.56 |
| 2017 | -0.04 | -0.41 | -0.86 |
| 2018 | 0.72 | 1.20 | 0.67 |
| 2019 | -0.28 | 0.65 | 0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.07 | 0.54 |
