# dx_common_blockholder

Common 5% blockholder graph (13D/13G, holders with <= 50 live blocks, top 10): peers' 21-session return, orthogonalised to own w/5-session and SIC2 returns [w=21, rank].

Family D, catalogue idea L5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year | 0.53% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.04 | -0.00 | 0.07 | -0.10 | 0.04 | 0.04 | 0.01 | 0.03 | 0.02 | -0.05 | 0.03 | -0.00 | 0.04 | 0.03 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.15 | 0.13 | -3.86% | 3.85% | 30.6% |
| 2 | -0.98 | 0.13 | -1.32% | 1.25% | 9.9% |
| 5 | -0.66 | 0.20 | -0.90% | 0.93% | 7.4% |
| 10 | -0.47 | 0.25 | -0.66% | 0.76% | 6.0% |
| 20 | -0.34 | 0.26 | -0.50% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.12 | 0.06 | 0.09 | 0.11 | 0.10 | 0.13 | 0.12 | 0.16 | 0.14 | 0.16 | 0.14 | 0.15 | 0.11 | 0.06 | 0.05 | 0.02 | 0.09 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | -0.26 | -0.84 |
| 2013 | 0.49 | 0.62 | -0.02 |
| 2014 | 0.44 | 0.51 | -0.06 |
| 2015 | 0.27 | 1.65 | 1.06 |
| 2016 | 0.14 | 1.62 | 1.01 |
| 2017 | -0.51 | -2.48 | -3.15 |
| 2018 | -0.37 | 0.45 | -0.17 |
| 2019 | 0.43 | -0.46 | -1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.29 | -0.01 |
