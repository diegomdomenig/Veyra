# dx_cfo_surprise_late10q__h80_z

EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is available, held h) kept only when the earnings release came more than 3 sessions earlier, i.e. the cash-flow statement is new information (catalogue section 4, interaction 5) [h=80, z].

Family D, catalogue idea EA15x4.5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.69 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | 0.0069 / 4.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 1.28% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.01 | 0.02 | -0.01 | 0.03 | 0.31 | 0.05 | 0.17 | -0.03 | -0.15 | -0.19 | -0.03 | -0.19 | 0.16 | 0.15 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.44 | -0.25% | 0.66% | 5.3% |
| 2 | -0.15 | 0.36 | -0.22% | 0.52% | 4.1% |
| 5 | -0.13 | 0.34 | -0.21% | 0.47% | 3.7% |
| 10 | -0.07 | 0.38 | -0.10% | 0.43% | 3.4% |
| 20 | 0.07 | 0.49 | 0.12% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.02 | 0.03 | 0.02 | 0.02 | 0.03 | 0.04 | 0.06 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.03 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 0.95 | 0.53 |
| 2013 | -0.89 | -2.45 | -2.96 |
| 2014 | -0.14 | 1.30 | 0.87 |
| 2015 | 0.45 | 1.60 | 1.23 |
| 2016 | 0.30 | -0.01 | -0.40 |
| 2017 | 0.13 | 0.87 | 0.47 |
| 2018 | 0.38 | 0.95 | 0.57 |
| 2019 | 0.06 | -0.03 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.05 | 0.14 |
