# dx_feb_13g_dump__h21_rank

13G stake changes: sum of percent-held changes (vs the filer's previous 13G, filers with <= 50 distinct 13G subjects so far) filed in the last 21 sessions [h=21, rank].

Family D, catalogue idea O15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.82% |
| long leg / short leg excess return a year | -0.80% / 0.88% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | -0.00 | -0.04 | -0.07 | 0.02 | -0.13 | -0.02 | -0.07 | 0.03 | 0.11 | 0.03 | 0.01 | 0.06 | -0.01 | 0.03 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.06 | -2.90% | 2.37% | 18.8% |
| 2 | -0.43 | -0.04 | -1.98% | 1.54% | 12.2% |
| 5 | -0.31 | 0.03 | -1.33% | 1.20% | 9.5% |
| 10 | -0.35 | -0.05 | -1.36% | 0.93% | 7.4% |
| 20 | -0.36 | -0.08 | -1.19% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.28 | 0.26 | 0.20 | 0.25 | 0.21 | 0.28 | 0.30 | 0.27 | 0.32 | 0.39 | 0.36 | 0.42 | 0.52 | 0.43 | 0.43 | 0.33 | 0.41 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.74 | -0.31 | -0.66 |
| 2013 | 0.27 | -1.06 | -1.50 |
| 2014 | 1.23 | -0.75 | -1.17 |
| 2015 | 1.41 | -0.44 | -0.76 |
| 2016 | -0.23 | 0.18 | -0.15 |
| 2017 | -0.38 | 0.39 | -0.00 |
| 2018 | 0.05 | 0.60 | 0.36 |
| 2019 | -0.16 | 0.85 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.21 | 0.42 |
