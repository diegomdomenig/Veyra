# dx_tenk_filing_drift

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=60, rank].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | 0.61% / -0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.02 | 0.03 | 0.05 | 0.00 | 0.03 | 0.05 | 0.04 | -0.01 | 0.01 | -0.02 | -0.01 | -0.00 | 0.06 | 0.01 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.10 | -1.65% | 1.18% | 9.4% |
| 2 | -0.49 | -0.00 | -1.07% | 0.81% | 6.5% |
| 5 | -0.42 | 0.02 | -0.88% | 0.67% | 5.3% |
| 10 | -0.51 | -0.10 | -1.01% | 0.55% | 4.4% |
| 20 | -0.70 | -0.30 | -1.20% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.10 | -0.09 | -0.14 | -0.15 | -0.12 | -0.10 | -0.11 | -0.09 | -0.10 | -0.05 | -0.09 | -0.05 | -0.03 | -0.05 | -0.02 | -0.03 | 0.04 | -0.03 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -0.38 | -0.80 |
| 2013 | 0.24 | 0.73 | 0.24 |
| 2014 | 0.17 | 0.16 | -0.34 |
| 2015 | -0.02 | 0.68 | 0.24 |
| 2016 | -0.19 | -1.31 | -1.74 |
| 2017 | -0.02 | 1.19 | 0.74 |
| 2018 | -0.30 | 0.11 | -0.32 |
| 2019 | 0.11 | -0.70 | -1.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.17 | 0.02 |
