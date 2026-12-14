# dx_analyst_coaction_graph__w42_rank

Analyst co-action graph (same broker acting on both names the same session, Benzinga rating items, trailing 24 months, top 10): peers' 42-session return, orthogonalised to own and SIC2 returns [w=42, rank].

Family D, catalogue idea L1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.16 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | 0.31% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.00 | -0.01 | -0.02 | -0.03 | 0.17 | 0.02 | 0.07 | -0.01 | -0.03 | -0.08 | -0.11 | -0.00 | 0.05 | 0.06 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 0.32 | -2.45% | 2.66% | 21.1% |
| 2 | -0.79 | 0.21 | -1.17% | 1.22% | 9.7% |
| 5 | -0.65 | 0.10 | -0.97% | 0.87% | 6.9% |
| 10 | -0.54 | 0.08 | -0.82% | 0.69% | 5.5% |
| 20 | -0.37 | 0.16 | -0.57% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.04 | 0.04 | -0.00 | -0.01 | -0.01 | 0.02 | 0.02 | 0.00 | -0.00 | -0.01 | -0.01 | 0.01 | 0.02 | 0.01 | 0.03 | 0.02 | 0.06 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 0.04 | -0.62 |
| 2013 | 0.40 | 0.79 | 0.16 |
| 2014 | 0.55 | 1.23 | 0.66 |
| 2015 | -0.09 | -0.46 | -0.95 |
| 2016 | 0.13 | 0.74 | 0.30 |
| 2017 | -0.48 | 0.36 | -0.13 |
| 2018 | 0.03 | -0.54 | -1.09 |
| 2019 | -0.28 | -0.80 | -1.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.15 | 0.28 |
