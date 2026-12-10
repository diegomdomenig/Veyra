# rev_id_5d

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
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 17.4% |
| cost-model cost a year | 3.18% |
| long leg / short leg excess return a year | 0.93% / 1.15% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.30 | 0.09 | -0.13 | -0.03 | 0.17 | -0.25 | -0.53 | -0.07 | -0.14 | 0.06 | 0.18 | 0.08 | 0.16 | -0.03 | 0.41 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.46 | 0.85 | -5.81% | 7.56% | 60.0% |
| 2 | -0.85 | 0.96 | -2.05% | 4.13% | 32.8% |
| 5 | -0.29 | 0.98 | -0.73% | 2.93% | 23.3% |
| 10 | -0.14 | 0.79 | -0.37% | 2.20% | 17.4% |
| 20 | -0.23 | 0.44 | -0.65% | 1.63% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.14 | 0.22 | 0.21 | 0.20 | 0.15 | 0.14 | 0.19 | 0.16 | 0.14 | 0.11 | 0.01 | -0.03 | 0.01 | -0.02 | 0.06 | 0.18 | 0.01 | -0.17 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.72 | 0.73 |
| 2013 | 0.78 | 2.26 | 1.05 |
| 2014 | 0.30 | -0.95 | -1.77 |
| 2015 | 0.86 | 0.01 | -0.82 |
| 2016 | 0.02 | 1.06 | 0.25 |
| 2017 | 0.67 | 1.59 | 0.37 |
| 2018 | 0.39 | -0.24 | -1.20 |
| 2019 | 0.01 | 1.69 | 0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.24 | 0.88 |
