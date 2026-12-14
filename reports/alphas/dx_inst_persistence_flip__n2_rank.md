# dx_inst_persistence_flip__n2_rank

Institutional demand: z of the last quarter's change in 13F ownership share minus z of the 2-quarter change before it [n=2, rank].

Family D, catalogue idea O10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year | 0.73% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | 0.04 | 0.00 | -0.03 | 0.04 | 0.19 | -0.09 | 0.03 | 0.03 | -0.08 | -0.02 | -0.01 | -0.04 | -0.00 | 0.06 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.42 | -1.17% | 1.73% | 13.7% |
| 2 | -0.14 | 0.46 | -0.27% | 0.88% | 7.0% |
| 5 | -0.03 | 0.46 | -0.05% | 0.68% | 5.4% |
| 10 | -0.04 | 0.40 | -0.07% | 0.58% | 4.6% |
| 20 | -0.04 | 0.37 | -0.07% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.23 | 0.22 | 0.22 | 0.24 | 0.25 | 0.22 | 0.24 | 0.28 | 0.27 | 0.26 | 0.26 | 0.21 | 0.20 | 0.20 | 0.20 | 0.22 | 0.17 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | -0.49 | -1.01 |
| 2013 | 0.41 | 1.15 | 0.54 |
| 2014 | 0.24 | 0.23 | -0.27 |
| 2015 | -0.06 | 0.77 | 0.35 |
| 2016 | 0.66 | 1.31 | 0.86 |
| 2017 | 0.14 | -0.34 | -0.85 |
| 2018 | 0.18 | -0.60 | -1.12 |
| 2019 | 0.62 | 1.51 | 1.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.28 | 0.28 |
