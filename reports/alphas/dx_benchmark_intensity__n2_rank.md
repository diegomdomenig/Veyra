# dx_benchmark_intensity__n2_rank

Minus the 2-quarter change in the share held by quasi-indexers (13F filers with more than 1,000 positions) [n=2, rank].

Family D, catalogue idea O17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.16% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | -0.06 | 0.08 | -0.07 | -0.02 | -0.28 | 0.01 | -0.07 | 0.01 | 0.05 | 0.09 | 0.02 | 0.14 | -0.05 | 0.12 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.33 | -0.30% | 0.46% | 3.6% |
| 2 | -0.19 | 0.35 | -0.24% | 0.42% | 3.3% |
| 5 | -0.14 | 0.37 | -0.18% | 0.39% | 3.1% |
| 10 | -0.13 | 0.35 | -0.17% | 0.36% | 2.9% |
| 20 | -0.18 | 0.27 | -0.24% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.00 | 0.02 | 0.03 | 0.03 | 0.03 | 0.04 | 0.03 | 0.03 | 0.06 | 0.06 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 2.46 | 1.96 |
| 2013 | -0.44 | -1.86 | -2.34 |
| 2014 | 0.08 | 0.28 | -0.26 |
| 2015 | -0.26 | -0.89 | -1.37 |
| 2016 | 0.24 | 1.21 | 0.77 |
| 2017 | -0.18 | -1.66 | -2.17 |
| 2018 | -0.10 | 0.48 | -0.01 |
| 2019 | 0.44 | 2.48 | 2.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.04 | -0.14 |
