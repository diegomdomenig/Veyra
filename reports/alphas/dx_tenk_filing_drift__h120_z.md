# dx_tenk_filing_drift__h120_z

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=120, z].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.56 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, best half-life | -0.20 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year | 0.34% / -0.75% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | -0.00 | -0.01 | 0.06 | 0.01 | 0.06 | 0.02 | 0.05 | -0.01 | 0.01 | -0.02 | 0.04 | -0.00 | 0.08 | 0.02 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.19 | -1.44% | 0.80% | 6.3% |
| 2 | -0.61 | -0.20 | -1.24% | 0.58% | 4.6% |
| 5 | -0.57 | -0.20 | -1.16% | 0.50% | 3.9% |
| 10 | -0.59 | -0.25 | -1.17% | 0.43% | 3.4% |
| 20 | -0.60 | -0.27 | -1.11% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.11 | -0.14 | -0.16 | -0.13 | -0.14 | -0.15 | -0.15 | -0.14 | -0.10 | -0.09 | -0.09 | -0.07 | -0.13 | -0.14 | -0.11 | -0.08 | -0.07 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.05 | -0.37 |
| 2013 | -0.08 | -0.00 | -0.36 |
| 2014 | 0.32 | 0.38 | 0.00 |
| 2015 | 0.13 | 0.99 | 0.60 |
| 2016 | -0.57 | -1.67 | -2.02 |
| 2017 | 0.18 | 0.28 | -0.08 |
| 2018 | -0.89 | -0.11 | -0.49 |
| 2019 | 0.45 | -1.25 | -1.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.17 | 0.01 |
