# dx_generic_entry_anda__h120_z

Generic entry: minus the first ANDA approval for an ingredient set on the holder of the matching NDA, weighted by the brand's share of the holder's FAERS reports (min 0.05), summed over h sessions [h=120, z].

Family D, catalogue idea HC5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | n/a |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **0.00** |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.84% / -0.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 0% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.07 | 0.05 | -0.10 | -0.12 | -0.07 | -0.03 | -0.12 | 0.07 | 0.10 | 0.04 | 0.11 | 0.07 | -0.07 | 0.05 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | n/a | n/a | 0.00% | 0.00% | 0.0% |
| 2 | 0.00 | 0.15 | 0.00% | 0.32% | 2.5% |
| 5 | 0.00 | 0.15 | 0.00% | 0.31% | 2.5% |
| 10 | 0.00 | 0.15 | 0.00% | 0.31% | 2.5% |
| 20 | 0.00 | 0.15 | 0.01% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | 1.36 | 1.16 |
| 2013 | nan | -0.72 | -0.89 |
| 2014 | nan | -1.21 | -1.37 |
| 2015 | nan | -1.56 | -1.73 |
| 2016 | nan | 1.46 | 1.36 |
| 2017 | nan | 2.11 | 1.97 |
| 2018 | nan | -1.16 | -1.29 |
| 2019 | nan | 0.53 | 0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
