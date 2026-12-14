# dx_analyst_coaction_graph__w42_z

Analyst co-action graph (same broker acting on both names the same session, Benzinga rating items, trailing 24 months, top 10): peers' 42-session return, orthogonalised to own and SIC2 returns [w=42, z].

Family D, catalogue idea L1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | 0.22% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.01 | -0.01 | -0.02 | -0.04 | 0.16 | 0.02 | 0.05 | -0.00 | -0.00 | -0.08 | -0.10 | 0.00 | 0.04 | 0.05 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | 0.25 | -2.64% | 2.81% | 22.3% |
| 2 | -0.79 | 0.11 | -1.33% | 1.27% | 10.1% |
| 5 | -0.67 | 0.00 | -1.13% | 0.89% | 7.1% |
| 10 | -0.55 | 0.01 | -0.94% | 0.70% | 5.6% |
| 20 | -0.36 | 0.11 | -0.62% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.04 | 0.04 | -0.01 | -0.02 | -0.02 | 0.02 | 0.01 | 0.01 | -0.00 | 0.00 | -0.02 | 0.02 | 0.03 | 0.02 | 0.04 | 0.02 | 0.06 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 0.25 | -0.39 |
| 2013 | 0.44 | 0.74 | 0.15 |
| 2014 | 0.46 | 1.44 | 0.93 |
| 2015 | -0.08 | -0.60 | -1.03 |
| 2016 | 0.17 | 0.89 | 0.51 |
| 2017 | -0.49 | 0.34 | -0.09 |
| 2018 | 0.04 | -1.03 | -1.52 |
| 2019 | -0.31 | -0.99 | -1.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.15 | 0.26 |
