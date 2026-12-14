# dx_div_paydate_drip__k5_z

Dividend pay date: yield, long at the close before the pay date, short for the 5 sessions after it (pay date used from the session after the declaration) [k=5, z].

Family D, catalogue idea F11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.83** |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 11.5% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year | 0.02% / 0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.21 | -0.05 | 0.09 | 0.16 | 0.46 | -0.03 | 0.36 | -0.09 | -0.54 | -0.23 | -0.27 | -0.29 | 0.19 | 0.54 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.70 | 0.54 | -8.96% | 9.73% | 77.2% |
| 2 | -3.19 | 0.22 | -5.03% | 5.12% | 40.7% |
| 5 | -2.13 | 0.20 | -3.08% | 3.11% | 24.7% |
| 10 | -1.36 | 0.24 | -2.02% | 2.12% | 16.8% |
| 20 | -0.83 | 0.19 | -1.37% | 1.44% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.22 | 0.38 | 0.21 | 0.43 | 0.25 | 0.32 | 0.13 | -0.12 | 0.09 | -0.04 | 0.24 | 0.22 | 0.22 | 0.01 | 0.15 | 0.29 | 0.07 | 0.04 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 0.76 | -0.47 |
| 2013 | 0.43 | 0.88 | -0.43 |
| 2014 | 1.01 | 0.40 | -1.04 |
| 2015 | -0.08 | 1.40 | 0.48 |
| 2016 | 0.25 | -3.40 | -4.27 |
| 2017 | -0.25 | 1.57 | 0.43 |
| 2018 | -0.39 | 0.72 | -0.21 |
| 2019 | -0.48 | 0.21 | -0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.17 | -0.03 |
