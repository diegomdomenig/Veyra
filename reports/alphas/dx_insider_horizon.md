# dx_insider_horizon

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=21, rank].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | 0.31% / 0.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.15 | -0.03 | -0.05 | -0.01 | -0.00 | -0.50 | -0.02 | -0.31 | -0.03 | 0.15 | 0.25 | 0.15 | 0.21 | -0.13 | 0.33 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.67 | -0.79% | 1.93% | 15.3% |
| 2 | -0.25 | 0.52 | -0.51% | 1.31% | 10.4% |
| 5 | -0.17 | 0.47 | -0.33% | 0.99% | 7.8% |
| 10 | -0.15 | 0.39 | -0.27% | 0.72% | 5.7% |
| 20 | -0.10 | 0.35 | -0.17% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.30 | 0.31 | 0.36 | 0.36 | 0.29 | 0.22 | 0.23 | 0.19 | 0.26 | 0.34 | 0.38 | 0.31 | 0.33 | 0.30 | 0.40 | 0.40 | 0.38 | 0.37 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 1.22 | 0.79 |
| 2013 | 0.62 | -0.60 | -1.18 |
| 2014 | 0.40 | -0.46 | -1.05 |
| 2015 | 0.80 | -0.49 | -0.89 |
| 2016 | -0.56 | 1.33 | 0.93 |
| 2017 | 0.52 | 0.43 | -0.14 |
| 2018 | -0.14 | -0.80 | -1.28 |
| 2019 | 0.74 | 1.32 | 0.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.43 | 0.40 |
