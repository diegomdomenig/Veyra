# dx_reserve_release__q8_rank

Reserve builds: change over q quarters of allowance for doubtful accounts / gross receivables plus warranty accrual / TTM revenue (whichever the firm reports); positive for builds, negative for releases [q=8, rank].

Family D, catalogue idea FN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -1.05 |
| IC t-stat (Newey-West, 10 lags) | -2.99 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, best half-life | -0.53 |
| **Sharpe, net of 5 bps/side** | **-0.88** |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | -0.33% / -0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | 0.05 | -0.03 | 0.04 | -0.01 | -0.09 | -0.04 | -0.13 | -0.01 | 0.02 | 0.01 | -0.02 | 0.01 | -0.04 | 0.04 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.57 | -1.48% | 0.37% | 3.0% |
| 2 | -0.93 | -0.56 | -1.38% | 0.30% | 2.4% |
| 5 | -0.91 | -0.55 | -1.36% | 0.29% | 2.3% |
| 10 | -0.88 | -0.53 | -1.32% | 0.27% | 2.2% |
| 20 | -0.89 | -0.55 | -1.34% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.28 | -0.30 | -0.30 | -0.30 | -0.31 | -0.30 | -0.30 | -0.30 | -0.31 | -0.30 | -0.29 | -0.29 | -0.28 | -0.27 | -0.26 | -0.25 | -0.26 | -0.26 | -0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.08 | -0.33 |
| 2013 | 0.14 | 0.42 | 0.05 |
| 2014 | -0.01 | -1.37 | -1.74 |
| 2015 | -0.48 | 1.18 | 0.80 |
| 2016 | -0.42 | -0.83 | -1.13 |
| 2017 | -1.10 | -1.28 | -1.59 |
| 2018 | -0.60 | -1.90 | -2.23 |
| 2019 | 0.13 | -0.29 | -0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.24 | -0.42 |
