# rev_id_21d.vol

Minus the 21-session intraday return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, best half-life | 0.89 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 13.7% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year | 1.13% / 0.73% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.28 | 0.07 | -0.13 | -0.02 | 0.17 | -0.18 | -0.43 | -0.05 | -0.15 | 0.05 | 0.15 | 0.09 | 0.13 | -0.02 | 0.30 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 1.09 | -1.64% | 3.65% | 29.0% |
| 2 | -0.06 | 0.89 | -0.12% | 1.72% | 13.7% |
| 5 | -0.10 | 0.62 | -0.20% | 1.26% | 10.0% |
| 10 | -0.25 | 0.32 | -0.56% | 1.01% | 8.0% |
| 20 | -0.44 | 0.01 | -1.03% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.28 | 0.22 | 0.20 | 0.19 | 0.19 | 0.17 | 0.10 | 0.04 | -0.01 | 0.00 | -0.02 | -0.10 | -0.14 | -0.11 | -0.17 | -0.16 | -0.22 | -0.26 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 1.74 | 0.67 |
| 2013 | 0.66 | 2.38 | 1.06 |
| 2014 | 0.23 | -0.91 | -1.81 |
| 2015 | -0.14 | -0.31 | -1.19 |
| 2016 | 1.10 | 0.99 | 0.17 |
| 2017 | 0.69 | 1.04 | -0.26 |
| 2018 | -0.14 | 0.03 | -0.89 |
| 2019 | 1.21 | 2.63 | 1.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.22 | 0.73 |
