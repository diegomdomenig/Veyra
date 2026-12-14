# dx_two_hop_peers

Two-hop business-text peers (A^2 minus first-order peers and self, top 10): their mean 126-session SIC2-relative return, orthogonalised to own w/5-session return and the first-order peers' mean [w=126, rank].

Family D, catalogue idea L6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.84 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, best half-life | -0.22 |
| **Sharpe, net of 5 bps/side** | **-0.73** |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 3.7% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.25% / -0.55% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | 0.05 | -0.02 | -0.04 | -0.01 | 0.04 | -0.04 | -0.05 | 0.03 | -0.03 | 0.05 | 0.00 | 0.00 | -0.06 | 0.03 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | -0.27 | -2.49% | 1.85% | 14.7% |
| 2 | -0.94 | -0.16 | -1.30% | 0.83% | 6.6% |
| 5 | -0.78 | -0.17 | -1.08% | 0.59% | 4.6% |
| 10 | -0.73 | -0.22 | -1.02% | 0.46% | 3.7% |
| 20 | -0.74 | -0.29 | -1.03% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.07 | -0.09 | -0.07 | -0.05 | -0.07 | -0.06 | -0.08 | -0.08 | -0.11 | -0.12 | -0.13 | -0.10 | -0.11 | -0.11 | -0.12 | -0.09 | -0.09 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | -0.34 | -0.86 |
| 2013 | -0.32 | 0.44 | -0.09 |
| 2014 | -0.37 | -0.41 | -0.98 |
| 2015 | -0.37 | -0.53 | -1.03 |
| 2016 | 0.18 | 0.46 | 0.02 |
| 2017 | -0.06 | -1.21 | -1.74 |
| 2018 | 0.48 | 0.60 | 0.08 |
| 2019 | -0.01 | -0.96 | -1.51 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.00 | -0.14 |
