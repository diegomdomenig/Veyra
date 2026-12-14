# dx_generic_entry_anda__h30_rank

Generic entry: minus the first ANDA approval for an ingredient set on the holder of the matching NDA, weighted by the brand's share of the holder's FAERS reports (min 0.05), summed over h sessions [h=30, rank].

Family D, catalogue idea HC5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year | 0.34% / 1.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.00 | -0.03 | -0.04 | 0.04 | 0.12 | 0.01 | 0.16 | -0.05 | -0.02 | -0.06 | -0.06 | -0.08 | 0.05 | 0.04 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.02 | -0.90% | 0.80% | 6.3% |
| 2 | 0.05 | 0.26 | 0.26% | 0.82% | 6.5% |
| 5 | -0.10 | 0.10 | -0.46% | 0.63% | 5.0% |
| 10 | -0.25 | -0.07 | -1.02% | 0.49% | 3.9% |
| 20 | -0.36 | -0.18 | -1.32% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.42 | 0.45 | 0.40 | 0.46 | 0.29 | 0.28 | 0.38 | 0.38 | 0.33 | 0.33 | 0.23 | 0.20 | 0.20 | 0.22 | 0.22 | 0.21 | 0.32 | 0.25 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.05 | -0.20 | -0.43 |
| 2013 | -0.62 | 0.40 | 0.15 |
| 2014 | 1.46 | -1.16 | -1.39 |
| 2015 | 1.16 | 0.93 | 0.68 |
| 2016 | -0.88 | 0.22 | 0.04 |
| 2017 | 0.95 | 0.89 | 0.68 |
| 2018 | -0.09 | 0.26 | 0.04 |
| 2019 | 0.47 | 0.56 | 0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.39 | 0.04 |
