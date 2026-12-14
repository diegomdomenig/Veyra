# dx_benchmark_intensity

Minus the 4-quarter change in the share held by quasi-indexers (13F filers with more than 1,000 positions) [n=4, rank].

Family D, catalogue idea O17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.30% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.06 | -0.04 | 0.08 | -0.07 | -0.08 | -0.33 | -0.03 | -0.13 | 0.05 | 0.10 | 0.13 | 0.02 | 0.18 | -0.08 | 0.15 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.27 | -0.28% | 0.37% | 3.0% |
| 2 | -0.15 | 0.31 | -0.20% | 0.35% | 2.8% |
| 5 | -0.13 | 0.32 | -0.16% | 0.33% | 2.6% |
| 10 | -0.13 | 0.30 | -0.17% | 0.31% | 2.5% |
| 20 | -0.18 | 0.24 | -0.23% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.04 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.04 | -0.03 | -0.02 | -0.02 | -0.03 | -0.02 | -0.03 | -0.04 | -0.03 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 2.46 | 2.00 |
| 2013 | -0.39 | -1.52 | -1.93 |
| 2014 | 0.06 | 0.39 | -0.10 |
| 2015 | -0.33 | -1.03 | -1.46 |
| 2016 | 0.03 | 0.98 | 0.57 |
| 2017 | -0.24 | -1.77 | -2.27 |
| 2018 | -0.01 | 1.09 | 0.64 |
| 2019 | 0.15 | 1.81 | 1.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.01 | 0.01 |
