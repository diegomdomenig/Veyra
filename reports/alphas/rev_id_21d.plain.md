# rev_id_21d.plain

Minus the 21-session intraday return.

Family A, catalogue idea A1; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 13.4% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year | 1.14% / 1.09% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.45 | 0.24 | -0.07 | 0.01 | -0.16 | -0.45 | -0.05 | -0.15 | 0.04 | 0.35 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.78 | -1.26% | 3.59% | 28.5% |
| 2 | 0.09 | 0.66 | 0.29% | 1.69% | 13.4% |
| 5 | 0.01 | 0.45 | 0.04% | 1.24% | 9.8% |
| 10 | -0.14 | 0.21 | -0.49% | 0.99% | 7.8% |
| 20 | -0.28 | -0.01 | -1.07% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.29 | 0.20 | 0.18 | 0.15 | 0.12 | 0.12 | 0.05 | 0.01 | -0.04 | -0.00 | -0.04 | -0.10 | -0.16 | -0.14 | -0.23 | -0.20 | -0.25 | -0.29 | -0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | 1.39 | 0.72 |
| 2013 | 0.79 | 1.94 | 1.05 |
| 2014 | 0.18 | -0.86 | -1.34 |
| 2015 | -0.36 | -0.17 | -0.70 |
| 2016 | 1.36 | 0.89 | 0.44 |
| 2017 | 0.64 | 1.17 | 0.28 |
| 2018 | -0.03 | -0.08 | -0.68 |
| 2019 | 1.44 | 2.01 | 1.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.23 | 0.74 |
