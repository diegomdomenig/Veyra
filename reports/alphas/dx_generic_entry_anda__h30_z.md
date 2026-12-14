# dx_generic_entry_anda__h30_z

Generic entry: minus the first ANDA approval for an ingredient set on the holder of the matching NDA, weighted by the brand's share of the holder's FAERS reports (min 0.05), summed over h sessions [h=30, z].

Family D, catalogue idea HC5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | 0.39% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.03 | -0.02 | -0.04 | 0.04 | 0.14 | 0.02 | 0.18 | -0.03 | -0.02 | -0.09 | -0.08 | -0.10 | 0.07 | 0.05 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.04 | -0.84% | 0.80% | 6.3% |
| 2 | -0.14 | 0.05 | -0.62% | 0.61% | 4.8% |
| 5 | -0.20 | -0.01 | -0.81% | 0.51% | 4.1% |
| 10 | -0.32 | -0.14 | -1.21% | 0.44% | 3.5% |
| 20 | -0.42 | -0.24 | -1.47% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.42 | 0.45 | 0.40 | 0.46 | 0.29 | 0.29 | 0.38 | 0.38 | 0.34 | 0.34 | 0.24 | 0.21 | 0.21 | 0.23 | 0.22 | 0.22 | 0.32 | 0.26 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.05 | 0.22 | 0.02 |
| 2013 | -0.62 | 0.01 | -0.18 |
| 2014 | 1.46 | -1.20 | -1.42 |
| 2015 | 1.16 | 0.53 | 0.34 |
| 2016 | -0.88 | -0.68 | -0.86 |
| 2017 | 0.94 | 0.65 | 0.45 |
| 2018 | -0.09 | 0.23 | 0.02 |
| 2019 | 0.45 | 0.63 | 0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.37 | 0.03 |
