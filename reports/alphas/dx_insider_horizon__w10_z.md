# dx_insider_horizon__w10_z

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=10, z].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0116 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.58 |
| **Sharpe, net of 5 bps/side** | **0.16** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year | 0.46% / 0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | -0.04 | -0.04 | -0.01 | -0.01 | -0.39 | 0.02 | -0.26 | -0.03 | 0.09 | 0.16 | 0.17 | 0.16 | -0.13 | 0.20 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.80 | -1.29% | 3.79% | 30.1% |
| 2 | -0.18 | 0.64 | -0.56% | 2.36% | 18.7% |
| 5 | -0.11 | 0.56 | -0.30% | 1.63% | 12.9% |
| 10 | 0.04 | 0.58 | 0.10% | 1.09% | 8.7% |
| 20 | 0.16 | 0.58 | 0.35% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.25 | 0.27 | 0.22 | 0.18 | 0.18 | 0.14 | 0.24 | 0.19 | 0.47 | 0.55 | 0.33 | 0.27 | 0.37 | 0.41 | 0.43 | 0.48 | 0.48 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 1.45 | 1.07 |
| 2013 | 0.47 | 0.27 | -0.33 |
| 2014 | -0.19 | -0.88 | -1.40 |
| 2015 | 0.63 | 0.26 | -0.12 |
| 2016 | -0.30 | 0.79 | 0.42 |
| 2017 | 0.46 | 0.85 | 0.24 |
| 2018 | -0.12 | -1.27 | -1.75 |
| 2019 | 0.68 | 2.14 | 1.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.19 | 0.35 |
