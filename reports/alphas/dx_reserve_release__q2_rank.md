# dx_reserve_release__q2_rank

Reserve builds: change over q quarters of allowance for doubtful accounts / gross receivables plus warranty accrual / TTM revenue (whichever the firm reports); positive for builds, negative for releases [q=2, rank].

Family D, catalogue idea FN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.91 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.28% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.00 | -0.01 | 0.01 | 0.05 | -0.05 | 0.03 | -0.08 | -0.04 | -0.02 | -0.00 | -0.08 | -0.02 | 0.01 | 0.02 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.06 | -0.68% | 0.54% | 4.3% |
| 2 | -0.41 | -0.02 | -0.70% | 0.42% | 3.3% |
| 5 | -0.42 | -0.05 | -0.72% | 0.39% | 3.1% |
| 10 | -0.37 | -0.02 | -0.65% | 0.37% | 2.9% |
| 20 | -0.28 | 0.05 | -0.51% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.12 | -0.11 | -0.13 | -0.11 | -0.11 | -0.10 | -0.09 | -0.09 | -0.10 | -0.11 | -0.11 | -0.10 | -0.11 | -0.10 | -0.09 | -0.10 | -0.08 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.34 | -0.64 | -0.97 |
| 2013 | -0.13 | 0.52 | 0.15 |
| 2014 | 0.32 | -0.06 | -0.43 |
| 2015 | -0.21 | -1.26 | -1.58 |
| 2016 | -0.49 | 0.10 | -0.22 |
| 2017 | 0.10 | 0.65 | 0.30 |
| 2018 | -0.15 | -0.12 | -0.44 |
| 2019 | 0.12 | 1.39 | 1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.09 | -0.24 |
