# dx_breadth_change__n1_rank

Change in 13F breadth (holders among filers present in both quarters) over the last 1 quarter(s), residual on 12-1 momentum [n=1, rank].

Family D, catalogue idea O9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 4.36 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.78 |
| **Sharpe, net of 5 bps/side** | **0.19** |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | 0.63% / 0.38% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.07 | 0.02 | 0.01 | -0.01 | 0.04 | 0.08 | -0.01 | 0.13 | 0.04 | -0.16 | -0.02 | -0.08 | -0.02 | 0.12 | 0.07 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.64 | -0.21% | 0.79% | 6.3% |
| 2 | 0.11 | 0.76 | 0.15% | 0.60% | 4.8% |
| 5 | 0.19 | 0.78 | 0.25% | 0.53% | 4.2% |
| 10 | 0.17 | 0.71 | 0.22% | 0.48% | 3.8% |
| 20 | 0.17 | 0.68 | 0.23% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.39 | 0.39 | 0.37 | 0.38 | 0.39 | 0.37 | 0.38 | 0.36 | 0.35 | 0.35 | 0.32 | 0.29 | 0.29 | 0.31 | 0.28 | 0.30 | 0.28 | 0.24 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 0.33 | -0.30 |
| 2013 | 0.21 | 0.25 | -0.46 |
| 2014 | 0.49 | 1.34 | 0.75 |
| 2015 | 0.39 | 0.61 | 0.04 |
| 2016 | 0.35 | 1.39 | 0.83 |
| 2017 | 0.56 | 1.36 | 0.80 |
| 2018 | 0.32 | 0.56 | -0.06 |
| 2019 | 0.26 | 0.30 | -0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.30 | 0.74 |
