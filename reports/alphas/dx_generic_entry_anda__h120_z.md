# dx_generic_entry_anda__h120_z

Generic entry: minus the first ANDA approval for an ingredient set on the holder of the matching NDA, weighted by the brand's share of the holder's FAERS reports (min 0.05), summed over h sessions [h=120, z].

Family D, catalogue idea HC5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 0.83% / -1.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.08 | -0.03 | -0.05 | 0.05 | 0.21 | 0.01 | 0.19 | -0.07 | -0.05 | -0.12 | -0.11 | -0.14 | 0.10 | 0.09 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.25 | -1.59% | 0.44% | 3.5% |
| 2 | -0.47 | -0.30 | -1.68% | 0.37% | 2.9% |
| 5 | -0.48 | -0.31 | -1.68% | 0.33% | 2.7% |
| 10 | -0.49 | -0.32 | -1.70% | 0.31% | 2.5% |
| 20 | -0.48 | -0.32 | -1.65% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.43 | 0.43 | 0.44 | 0.45 | 0.45 | 0.43 | 0.43 | 0.41 | 0.44 | 0.44 | 0.44 | 0.45 | 0.47 | 0.48 | 0.47 | 0.48 | 0.48 | 0.48 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.18 | 0.45 | 0.24 |
| 2013 | -0.36 | -1.29 | -1.51 |
| 2014 | 1.13 | -1.46 | -1.64 |
| 2015 | 1.41 | 0.71 | 0.55 |
| 2016 | -0.95 | -1.24 | -1.43 |
| 2017 | 0.44 | 0.04 | -0.15 |
| 2018 | 0.20 | 0.42 | 0.22 |
| 2019 | 0.16 | 0.37 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.24 | 0.11 |
