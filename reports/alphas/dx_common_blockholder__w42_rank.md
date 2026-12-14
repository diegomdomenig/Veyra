# dx_common_blockholder__w42_rank

Common 5% blockholder graph (13D/13G, holders with <= 50 live blocks, top 10): peers' 42-session return, orthogonalised to own w/5-session and SIC2 returns [w=42, rank].

Family D, catalogue idea L5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year | 0.44% / -0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.04 | -0.01 | 0.05 | -0.09 | 0.05 | 0.05 | 0.01 | 0.05 | 0.01 | -0.05 | 0.02 | -0.03 | 0.03 | 0.03 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | -0.03 | -3.12% | 2.82% | 22.4% |
| 2 | -0.85 | -0.01 | -1.17% | 0.91% | 7.2% |
| 5 | -0.69 | -0.03 | -0.96% | 0.67% | 5.3% |
| 10 | -0.58 | -0.00 | -0.81% | 0.55% | 4.4% |
| 20 | -0.49 | 0.02 | -0.69% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.05 | 0.02 | 0.03 | 0.06 | 0.03 | 0.01 | 0.02 | 0.02 | 0.06 | 0.08 | 0.06 | 0.08 | 0.03 | 0.04 | 0.08 | 0.05 | 0.07 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | 0.01 | -0.48 |
| 2013 | 0.21 | 0.48 | -0.07 |
| 2014 | 0.73 | 0.08 | -0.42 |
| 2015 | 0.28 | 1.04 | 0.57 |
| 2016 | 0.42 | 2.05 | 1.54 |
| 2017 | -0.56 | -2.69 | -3.25 |
| 2018 | -0.04 | -0.37 | -0.87 |
| 2019 | 0.09 | -1.05 | -1.55 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.13 | 0.17 |
