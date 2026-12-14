# dx_cfo_surprise_late10q__h20_z

EA15 (seasonal CFO surprise over its own std, from the session the 10-Q/10-K value is available, held h) kept only when the earnings release came more than 3 sessions earlier, i.e. the cash-flow statement is new information (catalogue section 4, interaction 5) [h=20, z].

Family D, catalogue idea EA15x4.5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0131 / 3.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 5.0% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | 0.56% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.07 | 0.02 | -0.01 | 0.00 | 0.04 | 0.30 | 0.04 | 0.18 | -0.03 | -0.15 | -0.17 | -0.08 | -0.18 | 0.13 | 0.13 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.92 | -1.08% | 2.81% | 22.3% |
| 2 | -0.40 | 0.59 | -0.82% | 1.77% | 14.1% |
| 5 | -0.49 | 0.35 | -0.91% | 1.31% | 10.4% |
| 10 | -0.48 | 0.23 | -0.78% | 0.91% | 7.3% |
| 20 | -0.31 | 0.26 | -0.48% | 0.64% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.23 | -0.09 | -0.03 | -0.15 | -0.18 | -0.21 | -0.22 | -0.19 | -0.23 | -0.20 | -0.20 | -0.19 | -0.16 | -0.18 | -0.29 | -0.17 | -0.20 | -0.31 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | 0.70 | 0.10 |
| 2013 | -0.62 | -4.10 | -4.87 |
| 2014 | -0.51 | 0.77 | 0.16 |
| 2015 | 0.07 | 1.39 | 0.93 |
| 2016 | 0.89 | -0.11 | -0.62 |
| 2017 | -0.88 | 1.36 | 0.75 |
| 2018 | 0.47 | 1.03 | 0.49 |
| 2019 | -0.16 | -0.23 | -0.87 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.17 | -0.13 |
