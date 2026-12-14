# dx_tenk_filing_drift__h120_rank

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=120, rank].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.24 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.56% / -0.96% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | 0.01 | 0.01 | 0.06 | 0.00 | 0.06 | 0.02 | 0.03 | -0.02 | 0.00 | -0.00 | 0.04 | 0.00 | 0.07 | 0.02 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.24 | -1.41% | 0.76% | 6.0% |
| 2 | -0.72 | -0.24 | -1.20% | 0.55% | 4.4% |
| 5 | -0.68 | -0.24 | -1.12% | 0.47% | 3.7% |
| 10 | -0.72 | -0.31 | -1.15% | 0.41% | 3.2% |
| 20 | -0.75 | -0.35 | -1.10% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.09 | -0.10 | -0.10 | -0.08 | -0.10 | -0.11 | -0.13 | -0.11 | -0.06 | -0.06 | -0.07 | -0.05 | -0.08 | -0.12 | -0.10 | -0.05 | -0.06 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 0.65 | 0.15 |
| 2013 | 0.01 | -0.11 | -0.55 |
| 2014 | 0.37 | 0.03 | -0.41 |
| 2015 | 0.11 | 0.78 | 0.35 |
| 2016 | -0.37 | -1.71 | -2.13 |
| 2017 | -0.08 | 0.03 | -0.43 |
| 2018 | -0.83 | -0.75 | -1.19 |
| 2019 | 0.33 | -0.64 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.14 | -0.04 |
