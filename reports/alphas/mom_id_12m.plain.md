# mom_id_12m.plain

12-1 month sum of intraday returns.

Family C, catalogue idea C16; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **0.26** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.75% / 0.85% |
| beta to the equal-weighted market | -0.08 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.47 | -0.12 | 0.11 | -0.01 | 0.80 | 0.14 | 0.33 | 0.20 | -0.26 | 0.83 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.50 | 0.63% | 1.10% | 8.8% |
| 2 | 0.24 | 0.44 | 0.97% | 0.54% | 4.3% |
| 5 | 0.25 | 0.41 | 1.00% | 0.40% | 3.2% |
| 10 | 0.26 | 0.40 | 1.02% | 0.33% | 2.6% |
| 20 | 0.26 | 0.39 | 1.02% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.92 | 0.87 | 0.87 | 0.88 | 0.89 | 0.89 | 0.91 | 0.90 | 0.89 | 0.87 | 0.88 | 0.90 | 0.90 | 0.89 | 0.89 | 0.89 | 0.90 | 0.88 | 0.88 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.57 | 0.37 | 0.24 |
| 2013 | 1.10 | 1.61 | 1.38 |
| 2014 | 0.64 | 0.30 | 0.07 |
| 2015 | 2.14 | 1.57 | 1.44 |
| 2016 | -0.54 | -0.79 | -0.90 |
| 2017 | 0.64 | 0.77 | 0.56 |
| 2018 | 1.44 | 0.30 | 0.14 |
| 2019 | 0.76 | 0.07 | -0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.97 | 1.12 | 0.85 |
