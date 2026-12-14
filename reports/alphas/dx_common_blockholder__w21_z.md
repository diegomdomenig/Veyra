# dx_common_blockholder__w21_z

Common 5% blockholder graph (13D/13G, holders with <= 50 live blocks, top 10): peers' 21-session return, orthogonalised to own w/5-session and SIC2 returns [w=21, z].

Family D, catalogue idea L5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year | 0.49% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.06 | 0.01 | 0.07 | -0.11 | 0.04 | 0.05 | 0.01 | 0.04 | 0.02 | -0.05 | 0.05 | 0.00 | 0.04 | 0.03 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.80 | 0.13 | -3.95% | 4.00% | 31.7% |
| 2 | -0.83 | 0.11 | -1.32% | 1.26% | 10.0% |
| 5 | -0.56 | 0.18 | -0.89% | 0.93% | 7.4% |
| 10 | -0.38 | 0.23 | -0.62% | 0.75% | 6.0% |
| 20 | -0.26 | 0.25 | -0.44% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.13 | 0.08 | 0.10 | 0.11 | 0.09 | 0.15 | 0.11 | 0.17 | 0.16 | 0.17 | 0.13 | 0.13 | 0.10 | 0.04 | 0.06 | 0.01 | 0.06 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.19 | 0.27 | -0.24 |
| 2013 | 0.47 | 0.58 | 0.05 |
| 2014 | 0.42 | 0.73 | 0.24 |
| 2015 | 0.31 | 1.04 | 0.53 |
| 2016 | 0.19 | 1.35 | 0.84 |
| 2017 | -0.60 | -2.03 | -2.59 |
| 2018 | -0.36 | 0.37 | -0.16 |
| 2019 | 0.40 | -0.75 | -1.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.26 | -0.03 |
