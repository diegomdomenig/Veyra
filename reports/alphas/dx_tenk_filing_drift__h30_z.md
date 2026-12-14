# dx_tenk_filing_drift__h30_z

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=30, z].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-0.66** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year | -0.63% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | 0.01 | 0.01 | 0.02 | -0.00 | 0.02 | 0.04 | 0.04 | -0.00 | 0.01 | -0.02 | -0.00 | -0.02 | 0.05 | 0.01 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.14 | -2.57% | 2.10% | 16.6% |
| 2 | -0.74 | -0.23 | -2.17% | 1.23% | 9.8% |
| 5 | -0.66 | -0.22 | -1.76% | 0.91% | 7.2% |
| 10 | -0.70 | -0.31 | -1.65% | 0.67% | 5.4% |
| 20 | -0.82 | -0.44 | -1.59% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | -0.03 | -0.00 | -0.00 | -0.10 | -0.13 | -0.11 | -0.04 | -0.06 | 0.03 | -0.02 | -0.11 | -0.03 | -0.04 | -0.05 | -0.18 | -0.14 | 0.06 | -0.10 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | -0.49 | -0.93 |
| 2013 | 0.09 | 0.37 | -0.13 |
| 2014 | 0.88 | 0.52 | 0.02 |
| 2015 | -0.05 | 0.77 | 0.33 |
| 2016 | 0.79 | -1.46 | -1.87 |
| 2017 | 0.20 | -0.02 | -0.47 |
| 2018 | -0.24 | -0.25 | -0.67 |
| 2019 | 0.80 | -0.85 | -1.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.28 | 0.14 |
