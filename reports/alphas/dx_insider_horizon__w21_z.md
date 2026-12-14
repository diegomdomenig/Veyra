# dx_insider_horizon__w21_z

Short-horizon insiders: non-plan open-market trades signed and weighted by 1 - the owner's horizon (|net| / gross of their past trade values for the issuer, >= 3 past filings), summed over the last w sessions [w=21, z].

Family D, catalogue idea IN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.53% / 0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.10 | -0.02 | -0.04 | 0.00 | -0.01 | -0.45 | 0.02 | -0.28 | -0.04 | 0.10 | 0.19 | 0.15 | 0.16 | -0.13 | 0.26 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.57 | -1.22% | 2.30% | 18.3% |
| 2 | -0.37 | 0.38 | -0.82% | 1.43% | 11.4% |
| 5 | -0.18 | 0.43 | -0.40% | 1.06% | 8.4% |
| 10 | -0.03 | 0.47 | -0.07% | 0.78% | 6.2% |
| 20 | 0.09 | 0.50 | 0.17% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.31 | 0.32 | 0.45 | 0.46 | 0.37 | 0.35 | 0.34 | 0.30 | 0.32 | 0.38 | 0.43 | 0.32 | 0.33 | 0.36 | 0.36 | 0.36 | 0.35 | 0.37 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 1.31 | 0.92 |
| 2013 | 0.47 | -0.31 | -0.86 |
| 2014 | 0.42 | 0.38 | -0.17 |
| 2015 | 0.96 | 0.07 | -0.33 |
| 2016 | -0.94 | 0.76 | 0.36 |
| 2017 | 0.58 | 0.28 | -0.22 |
| 2018 | 0.28 | -0.95 | -1.40 |
| 2019 | 0.74 | 1.63 | 1.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.43 | 0.48 |
