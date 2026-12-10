# rev_id_5d

Minus the 5-session intraday (open-to-close) return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 17.4% |
| cost-model cost a year | 3.18% |
| long leg / short leg excess return a year | 0.92% / 1.12% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.33 | 0.14 | -0.04 | -0.01 | -0.27 | -0.54 | -0.11 | -0.13 | 0.08 | 0.40 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | 0.84 | -5.83% | 7.56% | 60.0% |
| 2 | -0.86 | 0.95 | -2.08% | 4.13% | 32.8% |
| 5 | -0.30 | 0.97 | -0.76% | 2.93% | 23.3% |
| 10 | -0.15 | 0.77 | -0.41% | 2.20% | 17.4% |
| 20 | -0.24 | 0.42 | -0.70% | 1.63% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.14 | 0.21 | 0.20 | 0.20 | 0.14 | 0.13 | 0.18 | 0.15 | 0.13 | 0.11 | 0.02 | -0.03 | 0.01 | -0.02 | 0.06 | 0.18 | 0.01 | -0.16 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.80 | 0.80 |
| 2013 | 0.78 | 2.27 | 1.06 |
| 2014 | 0.28 | -0.97 | -1.78 |
| 2015 | 0.86 | -0.03 | -0.86 |
| 2016 | 0.03 | 1.10 | 0.29 |
| 2017 | 0.66 | 1.49 | 0.30 |
| 2018 | 0.37 | -0.34 | -1.29 |
| 2019 | -0.01 | 1.66 | 0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.24 | 0.87 |
