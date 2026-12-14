# dx_two_hop_peers__w63_rank

Two-hop business-text peers (A^2 minus first-order peers and self, top 10): their mean 63-session SIC2-relative return, orthogonalised to own w/5-session return and the first-order peers' mean [w=63, rank].

Family D, catalogue idea L6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.15% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | 0.01 | -0.01 | -0.03 | 0.00 | 0.06 | 0.02 | -0.04 | 0.04 | -0.04 | 0.03 | -0.02 | -0.01 | -0.04 | 0.02 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | -0.13 | -2.83% | 2.40% | 19.1% |
| 2 | -1.03 | -0.07 | -1.42% | 1.07% | 8.5% |
| 5 | -0.81 | -0.08 | -1.10% | 0.75% | 5.9% |
| 10 | -0.68 | -0.07 | -0.93% | 0.59% | 4.7% |
| 20 | -0.59 | -0.06 | -0.82% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.09 | -0.11 | -0.08 | -0.09 | -0.12 | -0.10 | -0.12 | -0.11 | -0.14 | -0.12 | -0.14 | -0.15 | -0.15 | -0.13 | -0.14 | -0.08 | -0.09 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.20 | -0.63 | -1.16 |
| 2013 | -0.16 | 0.91 | 0.41 |
| 2014 | -0.19 | -0.77 | -1.36 |
| 2015 | -0.09 | 0.55 | 0.01 |
| 2016 | 0.34 | 1.20 | 0.76 |
| 2017 | -0.23 | -0.83 | -1.40 |
| 2018 | 0.01 | -0.04 | -0.56 |
| 2019 | -0.21 | -1.40 | -1.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.02 | -0.13 |
