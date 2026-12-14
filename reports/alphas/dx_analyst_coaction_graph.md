# dx_analyst_coaction_graph

Analyst co-action graph (same broker acting on both names the same session, Benzinga rating items, trailing 24 months, top 10): peers' 21-session return, orthogonalised to own and SIC2 returns [w=21, rank].

Family D, catalogue idea L1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.29% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.00 | 0.00 | -0.02 | -0.04 | 0.14 | 0.03 | 0.06 | -0.01 | -0.01 | -0.07 | -0.10 | -0.01 | 0.03 | 0.04 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.44 | 0.22 | -3.61% | 3.69% | 29.3% |
| 2 | -1.40 | -0.06 | -2.07% | 1.73% | 13.8% |
| 5 | -1.18 | -0.17 | -1.77% | 1.27% | 10.1% |
| 10 | -0.94 | -0.13 | -1.46% | 1.01% | 8.0% |
| 20 | -0.65 | 0.01 | -1.04% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.15 | -0.18 | -0.20 | -0.19 | -0.19 | -0.10 | -0.13 | -0.17 | -0.13 | -0.13 | -0.10 | -0.03 | -0.02 | -0.04 | -0.06 | -0.07 | -0.03 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.04 | -0.15 | -1.00 |
| 2013 | 0.12 | 1.05 | 0.27 |
| 2014 | 0.44 | 2.01 | 1.36 |
| 2015 | 0.18 | -0.54 | -1.14 |
| 2016 | -0.27 | 0.85 | 0.29 |
| 2017 | -0.40 | -0.38 | -1.01 |
| 2018 | -0.09 | -1.16 | -1.85 |
| 2019 | -0.47 | -1.58 | -2.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.24 | 0.10 |
