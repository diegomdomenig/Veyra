# dx_div_paydate_drip__k3_z

Dividend pay date: yield, long at the close before the pay date, short for the 3 sessions after it (pay date used from the session after the declaration) [k=3, z].

Family D, catalogue idea F11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-1.22** |
| Sharpe, net, traded one session later | -1.30 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -1.95% |
| daily turnover | 15.2% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year | -0.13% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.21 | -0.06 | 0.09 | 0.16 | 0.45 | -0.03 | 0.35 | -0.09 | -0.52 | -0.24 | -0.27 | -0.29 | 0.19 | 0.51 | -1.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.11 | 0.59 | -12.67% | 13.87% | 110.1% |
| 2 | -4.44 | 0.18 | -7.37% | 7.42% | 58.9% |
| 5 | -3.05 | 0.12 | -4.38% | 4.30% | 34.2% |
| 10 | -1.98 | 0.17 | -2.85% | 2.84% | 22.6% |
| 20 | -1.22 | 0.14 | -1.95% | 1.92% | 15.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.22 | 0.28 | 0.12 | 0.28 | 0.11 | 0.36 | 0.24 | -0.01 | -0.02 | -0.08 | 0.24 | 0.23 | 0.25 | -0.06 | -0.02 | 0.26 | 0.12 | 0.11 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | 0.46 | -1.17 |
| 2013 | 0.20 | 0.94 | -0.76 |
| 2014 | 0.68 | 0.43 | -1.43 |
| 2015 | 0.40 | 1.32 | 0.08 |
| 2016 | 0.13 | -3.36 | -4.52 |
| 2017 | 0.61 | 1.32 | -0.21 |
| 2018 | -0.82 | 0.79 | -0.44 |
| 2019 | -0.38 | 0.14 | -1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.13 | -0.11 |
