# rev_id_21d.barra

Minus the 21-session intraday return.

Family A, catalogue idea A1; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 11.8% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year | 0.02% / 0.56% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.27 | 0.16 | -0.04 | -0.01 | -0.17 | -0.19 | -0.05 | -0.15 | 0.04 | 0.13 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | 0.82 | -2.77% | 4.15% | 32.9% |
| 2 | -0.60 | 0.52 | -1.19% | 1.98% | 15.7% |
| 5 | -0.58 | 0.30 | -1.15% | 1.49% | 11.8% |
| 10 | -0.65 | 0.10 | -1.30% | 1.24% | 9.8% |
| 20 | -0.75 | -0.08 | -1.50% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.18 | 0.10 | 0.09 | 0.06 | 0.04 | 0.07 | 0.02 | -0.04 | -0.05 | 0.02 | 0.01 | -0.07 | -0.14 | -0.09 | -0.23 | -0.25 | -0.24 | -0.24 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 1.98 | 1.07 |
| 2013 | 0.49 | 1.84 | 0.73 |
| 2014 | 0.27 | -1.77 | -2.58 |
| 2015 | -0.40 | -0.47 | -1.35 |
| 2016 | 1.16 | 0.51 | -0.22 |
| 2017 | 0.35 | 0.02 | -1.09 |
| 2018 | -0.56 | -0.89 | -1.72 |
| 2019 | 1.00 | 1.83 | 0.93 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.09 | 0.47 |
