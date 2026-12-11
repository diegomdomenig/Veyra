# rev_id_5d.vol

Minus the 5-session intraday (open-to-close) return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, best half-life | 0.90 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 17.3% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year | 1.13% / 0.85% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.30 | 0.07 | -0.13 | -0.02 | 0.16 | -0.24 | -0.51 | -0.07 | -0.14 | 0.06 | 0.17 | 0.09 | 0.14 | -0.02 | 0.39 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | 1.06 | -5.70% | 7.55% | 59.9% |
| 2 | -1.01 | 1.16 | -2.03% | 4.11% | 32.7% |
| 5 | -0.40 | 1.13 | -0.83% | 2.92% | 23.1% |
| 10 | -0.21 | 0.90 | -0.46% | 2.18% | 17.3% |
| 20 | -0.27 | 0.52 | -0.64% | 1.62% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.14 | 0.22 | 0.21 | 0.20 | 0.15 | 0.14 | 0.19 | 0.16 | 0.14 | 0.11 | 0.01 | -0.03 | 0.01 | -0.02 | 0.06 | 0.18 | 0.01 | -0.17 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.57 | 0.39 |
| 2013 | 0.78 | 2.77 | 1.27 |
| 2014 | 0.30 | -0.65 | -1.64 |
| 2015 | 0.86 | -0.06 | -1.09 |
| 2016 | 0.02 | 1.17 | 0.19 |
| 2017 | 0.67 | 1.29 | -0.20 |
| 2018 | 0.39 | -0.04 | -1.11 |
| 2019 | 0.01 | 1.94 | 0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | 0.88 |
