# dx_tenk_filing_drift__h30_rank

The reaction to the 10-K itself: 2-session market-adjusted return from the 10-K's known session, for 10-Ks filed at least 3 sessions after the earnings release, held h sessions [h=30, rank].

Family D, catalogue idea FB2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 8.1% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year | 0.18% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.02 | -0.01 | 0.02 | 0.01 | 0.02 | 0.05 | 0.01 | 0.00 | -0.04 | 0.00 | 0.01 | 0.00 | 0.06 | 0.01 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.00 | -2.41% | 2.15% | 17.1% |
| 2 | -0.54 | 0.11 | -1.35% | 1.37% | 10.9% |
| 5 | -0.47 | 0.07 | -1.10% | 1.02% | 8.1% |
| 10 | -0.54 | -0.06 | -1.15% | 0.77% | 6.1% |
| 20 | -0.71 | -0.27 | -1.30% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.01 | -0.01 | -0.02 | 0.00 | -0.00 | -0.02 | -0.09 | -0.08 | -0.02 | 0.04 | 0.03 | 0.05 | 0.01 | -0.09 | -0.18 | -0.15 | -0.06 | -0.06 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.42 | -0.95 | -1.51 |
| 2013 | -0.02 | 2.01 | 1.39 |
| 2014 | 0.84 | 0.39 | -0.23 |
| 2015 | -0.47 | 0.92 | 0.40 |
| 2016 | 0.85 | -1.76 | -2.29 |
| 2017 | -0.02 | 0.58 | 0.03 |
| 2018 | -0.26 | 0.64 | 0.12 |
| 2019 | 0.10 | -0.88 | -1.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.15 | 0.05 |
