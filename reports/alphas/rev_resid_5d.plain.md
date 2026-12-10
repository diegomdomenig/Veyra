# rev_resid_5d.plain

Minus the 5-session industry-relative return over its 63-session volatility.

Family A, catalogue idea A5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.61 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 13.1% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year | 1.51% / 0.88% |
| beta to the equal-weighted market | 0.10 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.48 | 0.20 | -0.16 | -0.00 | -0.48 | -0.42 | -0.20 | -0.16 | 0.16 | 0.53 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.85 | 0.63 | -5.59% | 7.24% | 57.4% |
| 2 | -0.61 | 0.81 | -1.87% | 4.11% | 32.6% |
| 5 | -0.09 | 0.90 | -0.28% | 2.96% | 23.5% |
| 10 | 0.11 | 0.82 | 0.40% | 2.23% | 17.7% |
| 20 | 0.13 | 0.61 | 0.49% | 1.65% | 13.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.26 | 0.22 | 0.23 | 0.24 | 0.20 | 0.19 | 0.23 | 0.23 | 0.25 | 0.23 | 0.06 | 0.02 | -0.08 | -0.16 | -0.00 | 0.20 | 0.06 | -0.05 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.41 | 2.07 | 1.49 |
| 2013 | 1.15 | 1.87 | 1.04 |
| 2014 | 0.98 | -0.11 | -0.59 |
| 2015 | 0.47 | -0.98 | -1.35 |
| 2016 | 0.19 | 1.26 | 0.86 |
| 2017 | 0.87 | 0.66 | 0.01 |
| 2018 | 0.78 | -0.10 | -0.59 |
| 2019 | 0.03 | 1.27 | 0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.42 | 0.96 |
