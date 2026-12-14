# dx_two_hop_peers__w63_z

Two-hop business-text peers (A^2 minus first-order peers and self, top 10): their mean 63-session SIC2-relative return, orthogonalised to own w/5-session return and the first-order peers' mean [w=63, z].

Family D, catalogue idea L6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.55 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.11% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.01 | -0.00 | -0.03 | -0.01 | 0.06 | 0.02 | -0.04 | 0.04 | -0.03 | 0.03 | -0.01 | -0.00 | -0.05 | 0.02 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.90 | -0.20 | -3.08% | 2.50% | 19.9% |
| 2 | -1.00 | -0.14 | -1.59% | 1.11% | 8.8% |
| 5 | -0.79 | -0.15 | -1.25% | 0.76% | 6.1% |
| 10 | -0.67 | -0.13 | -1.05% | 0.60% | 4.7% |
| 20 | -0.58 | -0.12 | -0.92% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.12 | -0.13 | -0.09 | -0.11 | -0.14 | -0.11 | -0.12 | -0.13 | -0.16 | -0.13 | -0.15 | -0.16 | -0.16 | -0.15 | -0.14 | -0.09 | -0.10 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.24 | -0.54 | -1.04 |
| 2013 | -0.22 | 0.61 | 0.16 |
| 2014 | -0.14 | -0.99 | -1.51 |
| 2015 | -0.16 | 0.81 | 0.30 |
| 2016 | 0.33 | 1.32 | 0.94 |
| 2017 | -0.34 | -0.77 | -1.25 |
| 2018 | -0.00 | -0.30 | -0.77 |
| 2019 | -0.23 | -1.69 | -2.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.06 | -0.19 |
