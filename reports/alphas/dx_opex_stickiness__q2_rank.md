# dx_opex_stickiness__q2_rank

Sticky costs: change in SG&A / revenue over q quarters, positive when revenue fell (capacity kept) and negative when revenue rose (cost bloat) [q=2, rank].

Family D, catalogue idea FN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.18 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.24** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.71% / -0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.07 | -0.06 | 0.05 | 0.17 | 0.07 | 0.03 | 0.08 | -0.08 | -0.07 | -0.12 | -0.22 | -0.14 | 0.06 | 0.09 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.07 | -0.73% | 0.61% | 4.9% |
| 2 | -0.32 | 0.11 | -0.53% | 0.48% | 3.8% |
| 5 | -0.28 | 0.12 | -0.48% | 0.44% | 3.5% |
| 10 | -0.25 | 0.13 | -0.43% | 0.40% | 3.2% |
| 20 | -0.24 | 0.11 | -0.43% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.14 | -0.10 | -0.09 | -0.10 | -0.10 | -0.11 | -0.11 | -0.14 | -0.13 | -0.10 | -0.10 | -0.11 | -0.10 | -0.11 | -0.10 | -0.10 | -0.10 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | -0.95 | -1.28 |
| 2013 | -0.55 | -0.87 | -1.28 |
| 2014 | -0.07 | 0.73 | 0.36 |
| 2015 | -0.20 | 0.31 | -0.03 |
| 2016 | -0.23 | -0.51 | -0.83 |
| 2017 | -0.37 | -0.07 | -0.42 |
| 2018 | 0.59 | 2.32 | 1.96 |
| 2019 | -0.15 | -0.16 | -0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.01 | -0.16 |
