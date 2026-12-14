# dx_tenk_filing_drift__h30_z

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=30, z].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0068 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 8.2% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year | 0.03% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | 0.01 | -0.01 | 0.02 | -0.00 | 0.03 | 0.05 | 0.01 | 0.00 | -0.02 | 0.01 | 0.01 | 0.02 | 0.07 | 0.01 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.01 | -2.38% | 2.15% | 17.1% |
| 2 | -0.40 | 0.19 | -1.10% | 1.38% | 10.9% |
| 5 | -0.33 | 0.17 | -0.84% | 1.04% | 8.2% |
| 10 | -0.40 | 0.04 | -0.96% | 0.80% | 6.3% |
| 20 | -0.51 | -0.12 | -1.10% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.04 | 0.04 | -0.03 | -0.03 | -0.03 | -0.06 | -0.08 | -0.11 | -0.08 | -0.02 | -0.05 | -0.03 | -0.03 | -0.13 | -0.16 | -0.09 | -0.10 | -0.12 | -0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.45 | -0.90 | -1.39 |
| 2013 | -0.10 | 1.81 | 1.27 |
| 2014 | 1.14 | 0.86 | 0.30 |
| 2015 | -0.06 | 1.03 | 0.57 |
| 2016 | 0.81 | -1.26 | -1.75 |
| 2017 | -0.05 | 0.51 | 0.01 |
| 2018 | -0.31 | 0.60 | 0.10 |
| 2019 | -0.10 | -1.02 | -1.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.33 | 0.08 |
