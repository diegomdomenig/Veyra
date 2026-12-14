# dx_tenk_filing_drift__h120_z

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=120, z].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.25 |
| **Sharpe, net of 5 bps/side** | **-0.63** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year | 0.30% / -0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.00 | -0.01 | 0.06 | 0.01 | 0.06 | 0.02 | 0.04 | -0.01 | 0.02 | -0.02 | 0.05 | -0.00 | 0.08 | 0.02 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.24 | -1.51% | 0.79% | 6.2% |
| 2 | -0.67 | -0.25 | -1.32% | 0.58% | 4.6% |
| 5 | -0.63 | -0.25 | -1.23% | 0.49% | 3.9% |
| 10 | -0.65 | -0.29 | -1.24% | 0.43% | 3.4% |
| 20 | -0.65 | -0.31 | -1.18% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.11 | -0.14 | -0.15 | -0.11 | -0.13 | -0.16 | -0.15 | -0.14 | -0.10 | -0.09 | -0.09 | -0.07 | -0.12 | -0.13 | -0.09 | -0.06 | -0.07 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.00 | -0.06 | -0.50 |
| 2013 | -0.10 | -0.34 | -0.70 |
| 2014 | 0.35 | 0.14 | -0.24 |
| 2015 | 0.02 | 1.06 | 0.67 |
| 2016 | -0.40 | -1.49 | -1.87 |
| 2017 | 0.05 | 0.32 | -0.05 |
| 2018 | -0.93 | -0.28 | -0.67 |
| 2019 | 0.43 | -1.20 | -1.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.15 | 0.01 |
