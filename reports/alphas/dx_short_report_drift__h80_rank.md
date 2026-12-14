# dx_short_report_drift__h80_rank

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=80, rank].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.32 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.57** |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 4.43% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year | 0.46% / 4.75% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.06 | 0.02 | -0.01 | -0.09 | -0.09 | 0.01 | -0.05 | 0.01 | 0.05 | -0.01 | 0.02 | 0.03 | -0.04 | 0.02 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.46 | 2.91% | 0.98% | 7.8% |
| 2 | 0.36 | 0.48 | 3.16% | 0.79% | 6.3% |
| 5 | 0.34 | 0.45 | 2.92% | 0.69% | 5.4% |
| 10 | 0.43 | 0.53 | 3.53% | 0.61% | 4.9% |
| 20 | 0.57 | 0.68 | 4.43% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.25 | -0.22 | -0.14 | -0.17 | -0.17 | -0.19 | -0.16 | -0.14 | -0.19 | -0.21 | -0.20 | -0.15 | -0.16 | -0.24 | -0.28 | -0.25 | -0.21 | -0.24 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.54 | 1.43 | 1.36 |
| 2013 | -1.12 | -0.47 | -0.58 |
| 2014 | 0.06 | 1.80 | 1.67 |
| 2015 | -0.08 | 0.99 | 0.91 |
| 2016 | -0.79 | 0.69 | 0.58 |
| 2017 | -0.09 | -0.98 | -1.10 |
| 2018 | 0.28 | 1.40 | 1.26 |
| 2019 | -0.03 | -0.34 | -0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.50 | -0.52 | -0.19 |
