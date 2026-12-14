# dx_cfo_surprise_late10q__h40_z

EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is available, held h) kept only when the earnings release came more than 3 sessions earlier, i.e. the cash-flow statement is new information (catalogue section 4, interaction 5) [h=40, z].

Family D, catalogue idea EA15x4.5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0094 / 4.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 1.11% / -0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.01 | -0.00 | 0.00 | 0.03 | 0.31 | 0.04 | 0.18 | -0.04 | -0.15 | -0.17 | -0.06 | -0.18 | 0.14 | 0.14 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.72 | -0.71% | 1.68% | 13.3% |
| 2 | -0.45 | 0.38 | -0.74% | 1.11% | 8.8% |
| 5 | -0.52 | 0.15 | -0.84% | 0.84% | 6.7% |
| 10 | -0.42 | 0.14 | -0.67% | 0.65% | 5.1% |
| 20 | -0.21 | 0.27 | -0.33% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.09 | -0.10 | -0.11 | -0.14 | -0.17 | -0.23 | -0.19 | -0.17 | -0.23 | -0.18 | -0.15 | -0.08 | -0.14 | -0.19 | -0.22 | -0.22 | -0.23 | -0.27 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 0.95 | 0.47 |
| 2013 | -0.93 | -3.43 | -4.02 |
| 2014 | -0.31 | 0.92 | 0.41 |
| 2015 | 0.48 | 2.00 | 1.58 |
| 2016 | 0.67 | -0.15 | -0.58 |
| 2017 | -0.39 | 0.76 | 0.27 |
| 2018 | 0.17 | 0.78 | 0.34 |
| 2019 | -0.39 | -0.65 | -1.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.18 | 0.03 |
