# dx_ftd_constraint__n5_z

Minus fails-to-deliver over shares outstanding (latest SEC publication, mean over its settlement dates), 5-session mean [n=5, z].

Family D, catalogue idea S7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.37** |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 0.26% / 1.54% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.14 | 0.22 | 0.10 | -0.36 | 0.11 | -0.03 | 0.13 | 0.15 | -0.02 | -0.03 | 0.19 | -0.02 | -0.01 | 0.25 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.15 | -1.41% | 1.52% | 12.1% |
| 2 | -0.26 | 0.36 | -0.64% | 1.28% | 10.1% |
| 5 | 0.05 | 0.54 | 0.12% | 1.00% | 8.0% |
| 10 | 0.26 | 0.65 | 0.68% | 0.76% | 6.0% |
| 20 | 0.37 | 0.68 | 0.99% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.20 | -0.19 | -0.18 | -0.17 | -0.17 | -0.17 | -0.17 | -0.14 | -0.12 | -0.12 | -0.11 | -0.11 | -0.14 | -0.15 | -0.16 | -0.16 | -0.17 | -0.17 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.63 | -0.23 | -0.50 |
| 2013 | -0.40 | -0.38 | -0.70 |
| 2014 | -0.09 | 2.77 | 2.48 |
| 2015 | -0.30 | 1.94 | 1.63 |
| 2016 | 0.50 | -0.14 | -0.41 |
| 2017 | 0.03 | 0.71 | 0.38 |
| 2018 | -0.74 | -0.19 | -0.59 |
| 2019 | -0.06 | 0.96 | 0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.10 | -0.09 |
