# dx_insider_horizon__w42_z

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=42, z].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.32 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.53 |
| **Sharpe, net of 5 bps/side** | **0.21** |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.43% / 0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.09 | -0.03 | -0.01 | -0.03 | -0.02 | -0.40 | 0.02 | -0.25 | -0.03 | 0.11 | 0.17 | 0.14 | 0.16 | -0.12 | 0.20 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.70 | 0.20% | 1.20% | 9.5% |
| 2 | 0.13 | 0.59 | 0.31% | 0.83% | 6.6% |
| 5 | 0.15 | 0.55 | 0.34% | 0.68% | 5.4% |
| 10 | 0.18 | 0.54 | 0.42% | 0.56% | 4.4% |
| 20 | 0.21 | 0.53 | 0.46% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.51 | 0.48 | 0.49 | 0.47 | 0.44 | 0.46 | 0.44 | 0.42 | 0.42 | 0.52 | 0.53 | 0.48 | 0.47 | 0.48 | 0.50 | 0.51 | 0.59 | 0.59 | 0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.16 | 0.91 | 0.61 |
| 2013 | 0.72 | -0.29 | -0.65 |
| 2014 | 0.79 | -1.15 | -1.52 |
| 2015 | 0.76 | -0.31 | -0.62 |
| 2016 | -0.51 | 1.30 | 1.02 |
| 2017 | 0.61 | 1.68 | 1.25 |
| 2018 | 0.29 | -0.11 | -0.47 |
| 2019 | 1.13 | 1.66 | 1.41 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.55 | 0.62 |
