# dx_tenk_filing_drift__h60_z

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=60, z].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.23% / -0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.01 | 0.01 | 0.06 | 0.01 | 0.05 | 0.06 | 0.05 | -0.02 | 0.01 | -0.03 | -0.02 | 0.00 | 0.07 | 0.02 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.22 | -2.04% | 1.25% | 9.9% |
| 2 | -0.56 | -0.10 | -1.33% | 0.85% | 6.8% |
| 5 | -0.48 | -0.08 | -1.12% | 0.69% | 5.5% |
| 10 | -0.54 | -0.16 | -1.17% | 0.57% | 4.6% |
| 20 | -0.63 | -0.27 | -1.24% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.14 | -0.12 | -0.19 | -0.18 | -0.11 | -0.09 | -0.08 | -0.06 | -0.07 | -0.04 | -0.11 | -0.06 | -0.05 | -0.07 | -0.08 | -0.11 | -0.05 | -0.12 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | -0.59 | -0.99 |
| 2013 | 0.12 | 0.27 | -0.17 |
| 2014 | 0.27 | 0.16 | -0.30 |
| 2015 | -0.00 | 0.80 | 0.37 |
| 2016 | -0.15 | -1.22 | -1.61 |
| 2017 | -0.18 | 0.75 | 0.31 |
| 2018 | -0.47 | 0.26 | -0.17 |
| 2019 | 0.09 | -0.67 | -1.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.22 | -0.02 |
