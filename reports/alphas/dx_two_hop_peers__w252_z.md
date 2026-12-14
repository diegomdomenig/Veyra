# dx_two_hop_peers__w252_z

Two-hop business-text peers (A^2 minus first-order peers and self, top 10): their mean 252-session SIC2-relative return, orthogonalised to own w/5-session return and the first-order peers' mean [w=252, z].

Family D, catalogue idea L6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, best half-life | -0.28 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.26% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | 0.04 | 0.02 | -0.04 | 0.01 | 0.06 | -0.06 | -0.10 | 0.05 | -0.02 | -0.01 | -0.01 | 0.00 | -0.03 | 0.03 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | -0.25 | -2.15% | 1.50% | 11.9% |
| 2 | -0.80 | -0.21 | -1.27% | 0.69% | 5.5% |
| 5 | -0.71 | -0.25 | -1.14% | 0.49% | 3.9% |
| 10 | -0.68 | -0.28 | -1.09% | 0.40% | 3.1% |
| 20 | -0.69 | -0.33 | -1.11% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.11 | -0.13 | -0.15 | -0.13 | -0.12 | -0.13 | -0.13 | -0.14 | -0.16 | -0.17 | -0.14 | -0.13 | -0.12 | -0.11 | -0.10 | -0.10 | -0.08 | -0.08 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.25 | -0.34 | -0.79 |
| 2013 | -0.34 | 0.62 | 0.16 |
| 2014 | -0.44 | -1.57 | -2.03 |
| 2015 | -0.24 | -0.34 | -0.72 |
| 2016 | 0.21 | 0.59 | 0.27 |
| 2017 | -0.35 | -1.26 | -1.69 |
| 2018 | 0.47 | 0.33 | -0.06 |
| 2019 | -0.09 | -0.78 | -1.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.07 | -0.24 |
