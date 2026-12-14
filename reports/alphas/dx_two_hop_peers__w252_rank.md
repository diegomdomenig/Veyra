# dx_two_hop_peers__w252_rank

Two-hop business-text peers (A^2 minus first-order peers and self, top 10): their mean 252-session SIC2-relative return, orthogonalised to own w/5-session return and the first-order peers' mean [w=252, rank].

Family D, catalogue idea L6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.27 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.33 |
| **Sharpe, net of 5 bps/side** | **-0.73** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 0.15% / -0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | 0.05 | -0.00 | -0.05 | 0.01 | 0.05 | -0.07 | -0.10 | 0.06 | -0.03 | -0.00 | 0.00 | 0.02 | -0.03 | 0.04 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.44 | -0.24 | -2.04% | 1.45% | 11.5% |
| 2 | -0.87 | -0.21 | -1.20% | 0.67% | 5.3% |
| 5 | -0.77 | -0.25 | -1.08% | 0.48% | 3.8% |
| 10 | -0.73 | -0.28 | -1.03% | 0.39% | 3.1% |
| 20 | -0.73 | -0.33 | -1.04% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.09 | -0.11 | -0.13 | -0.11 | -0.09 | -0.10 | -0.11 | -0.12 | -0.15 | -0.17 | -0.13 | -0.13 | -0.11 | -0.10 | -0.09 | -0.09 | -0.06 | -0.05 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | -0.13 | -0.56 |
| 2013 | -0.28 | 0.73 | 0.29 |
| 2014 | -0.46 | -1.50 | -1.93 |
| 2015 | -0.27 | -0.50 | -0.86 |
| 2016 | 0.19 | 0.28 | -0.06 |
| 2017 | -0.44 | -1.49 | -1.96 |
| 2018 | 0.56 | 0.61 | 0.22 |
| 2019 | -0.02 | -0.97 | -1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.01 | -0.22 |
