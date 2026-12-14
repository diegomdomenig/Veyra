# dx_analyst_coaction_graph__w10_rank

Analyst co-action graph (same broker acting on both names the same session, Benzinga rating items, trailing 24 months, top 10): peers' 10-session return, orthogonalised to own and SIC2 returns [w=10, rank].

Family D, catalogue idea L1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-1.02** |
| Sharpe, net, traded one session later | -1.06 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.66% |
| daily turnover | 9.2% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year | 0.10% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | -0.00 | 0.02 | -0.02 | -0.03 | 0.12 | 0.07 | 0.07 | -0.01 | -0.01 | -0.08 | -0.10 | -0.02 | 0.03 | 0.04 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.21 | 0.56 | -4.71% | 5.28% | 41.9% |
| 2 | -1.82 | 0.15 | -2.69% | 2.67% | 21.2% |
| 5 | -1.56 | -0.10 | -2.38% | 1.97% | 15.7% |
| 10 | -1.34 | -0.21 | -2.11% | 1.53% | 12.1% |
| 20 | -1.02 | -0.15 | -1.66% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.04 | -0.12 | -0.12 | -0.21 | -0.16 | -0.16 | -0.09 | -0.13 | -0.15 | -0.17 | -0.13 | -0.11 | -0.07 | -0.08 | -0.11 | -0.12 | -0.18 | -0.12 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | -0.06 | -1.14 |
| 2013 | 0.00 | 0.96 | -0.08 |
| 2014 | 0.30 | 1.60 | 0.78 |
| 2015 | 0.12 | -0.52 | -1.31 |
| 2016 | 0.20 | 0.80 | 0.05 |
| 2017 | -0.06 | -0.97 | -1.81 |
| 2018 | -0.06 | -1.02 | -1.99 |
| 2019 | -0.40 | -1.93 | -2.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.14 | 0.26 |
