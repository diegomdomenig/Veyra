# dx_opex_stickiness

Sticky costs: change in SG&A / revenue over q quarters, positive when revenue fell (capacity kept) and negative when revenue rose (cost bloat) [q=4, rank].

Family D, catalogue idea FN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.92 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | 0.80% / -0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | 0.16 | -0.09 | 0.03 | 0.09 | 0.07 | -0.01 | 0.06 | -0.03 | -0.06 | -0.04 | -0.23 | -0.10 | 0.09 | 0.09 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.01 | -0.79% | 0.56% | 4.4% |
| 2 | -0.36 | 0.05 | -0.61% | 0.44% | 3.5% |
| 5 | -0.38 | 0.01 | -0.64% | 0.40% | 3.2% |
| 10 | -0.39 | -0.02 | -0.67% | 0.38% | 3.0% |
| 20 | -0.40 | -0.06 | -0.70% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.08 | -0.10 | -0.10 | -0.09 | -0.08 | -0.09 | -0.08 | -0.09 | -0.10 | -0.11 | -0.11 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.14 | -0.13 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | -0.36 | -0.79 |
| 2013 | -0.45 | -0.67 | -1.14 |
| 2014 | 0.19 | 1.06 | 0.60 |
| 2015 | -0.42 | -0.51 | -0.89 |
| 2016 | -0.47 | -0.60 | -1.00 |
| 2017 | 0.43 | -0.26 | -0.68 |
| 2018 | 0.63 | 1.34 | 0.99 |
| 2019 | -0.51 | 0.25 | -0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | 0.22 | -0.11 |
