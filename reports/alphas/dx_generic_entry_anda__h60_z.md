# dx_generic_entry_anda__h60_z

Generic entry: minus the first ANDA approval for an ingredient set on the holder of the matching NDA, weighted by the brand's share of the holder's FAERS reports (min 0.05), summed over h sessions [h=60, z].

Family D, catalogue idea HC5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.21 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, best half-life | -0.27 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -1.64% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.51% / -1.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.07 | -0.06 | -0.05 | 0.05 | 0.19 | -0.00 | 0.17 | -0.03 | -0.04 | -0.11 | -0.10 | -0.12 | 0.08 | 0.07 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.42 | -2.61% | 0.63% | 5.0% |
| 2 | -0.50 | -0.32 | -2.03% | 0.48% | 3.8% |
| 5 | -0.44 | -0.27 | -1.72% | 0.42% | 3.3% |
| 10 | -0.43 | -0.27 | -1.64% | 0.37% | 3.0% |
| 20 | -0.45 | -0.29 | -1.63% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.36 | 0.37 | 0.43 | 0.43 | 0.44 | 0.45 | 0.46 | 0.40 | 0.43 | 0.40 | 0.39 | 0.37 | 0.40 | 0.38 | 0.37 | 0.39 | 0.39 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.90 | 0.27 | 0.07 |
| 2013 | -0.06 | -0.38 | -0.56 |
| 2014 | 1.18 | -1.41 | -1.56 |
| 2015 | 1.16 | -0.38 | -0.53 |
| 2016 | -0.99 | -0.63 | -0.80 |
| 2017 | 0.66 | 0.22 | 0.06 |
| 2018 | 0.08 | 0.08 | -0.09 |
| 2019 | 0.05 | 0.46 | 0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.27 | 0.02 |
