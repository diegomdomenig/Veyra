# dx_common_blockholder__w42_z

Common 5% blockholder graph (13D/13G, holders with <= 50 live blocks, top 10): peers' 42-session return, orthogonalised to own w/5-session and SIC2 returns [w=42, z].

Family D, catalogue idea L5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year | 0.52% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.05 | -0.00 | 0.05 | -0.09 | 0.05 | 0.05 | 0.02 | 0.05 | 0.02 | -0.05 | 0.03 | -0.03 | 0.03 | 0.03 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | -0.05 | -3.29% | 2.92% | 23.2% |
| 2 | -0.64 | 0.09 | -1.03% | 0.93% | 7.4% |
| 5 | -0.53 | 0.04 | -0.86% | 0.68% | 5.4% |
| 10 | -0.46 | 0.03 | -0.75% | 0.56% | 4.4% |
| 20 | -0.41 | 0.03 | -0.66% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.08 | 0.05 | 0.03 | 0.03 | 0.07 | 0.05 | 0.03 | 0.03 | 0.03 | 0.06 | 0.08 | 0.08 | 0.10 | 0.07 | 0.07 | 0.09 | 0.05 | 0.06 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.32 | -0.11 |
| 2013 | 0.29 | 0.50 | 0.05 |
| 2014 | 0.68 | 0.23 | -0.20 |
| 2015 | 0.34 | 0.56 | 0.15 |
| 2016 | 0.41 | 1.83 | 1.38 |
| 2017 | -0.52 | -2.45 | -2.93 |
| 2018 | -0.12 | -0.17 | -0.62 |
| 2019 | 0.03 | -1.05 | -1.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.06 | 0.22 |
