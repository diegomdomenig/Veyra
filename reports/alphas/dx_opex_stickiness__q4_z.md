# dx_opex_stickiness__q4_z

Sticky costs: change in SG&A / revenue over q quarters, positive when revenue fell (capacity kept) and negative when revenue rose (cost bloat) [q=4, z].

Family D, catalogue idea FN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year | 1.15% / -0.84% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | 0.24 | -0.17 | 0.07 | 0.09 | 0.11 | -0.03 | 0.16 | -0.06 | -0.09 | -0.09 | -0.35 | -0.14 | 0.20 | 0.21 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.01 | -0.96% | 0.74% | 5.8% |
| 2 | -0.12 | 0.08 | -0.48% | 0.54% | 4.3% |
| 5 | -0.11 | 0.07 | -0.43% | 0.48% | 3.8% |
| 10 | -0.11 | 0.06 | -0.44% | 0.44% | 3.5% |
| 20 | -0.11 | 0.05 | -0.46% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.08 | -0.09 | -0.05 | -0.05 | -0.06 | -0.06 | -0.03 | -0.00 | -0.01 | -0.01 | -0.02 | -0.03 | -0.03 | -0.06 | -0.04 | -0.03 | -0.03 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.21 | -0.13 | -0.34 |
| 2013 | -0.46 | -0.46 | -0.67 |
| 2014 | -0.09 | -1.01 | -1.26 |
| 2015 | -0.00 | -0.22 | -0.43 |
| 2016 | -0.37 | -0.80 | -1.00 |
| 2017 | 0.54 | -0.09 | -0.28 |
| 2018 | 0.85 | 1.07 | 0.93 |
| 2019 | -0.65 | 1.08 | 0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | 0.31 | -0.04 |
