# dx_opex_stickiness__q8_rank

Sticky costs: change in SG&A / revenue over q quarters, positive when revenue fell (capacity kept) and negative when revenue rose (cost bloat) [q=8, rank].

Family D, catalogue idea FN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, best half-life | 0.29 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.83% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 47% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.04 | 0.12 | -0.04 | 0.03 | 0.08 | 0.10 | -0.02 | 0.05 | -0.04 | -0.03 | -0.01 | -0.18 | -0.09 | 0.07 | 0.06 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.32 | -0.22% | 0.51% | 4.0% |
| 2 | -0.10 | 0.29 | -0.17% | 0.40% | 3.2% |
| 5 | -0.15 | 0.22 | -0.25% | 0.37% | 2.9% |
| 10 | -0.22 | 0.13 | -0.37% | 0.34% | 2.7% |
| 20 | -0.33 | 0.00 | -0.56% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.11 | 0.10 | 0.10 | 0.08 | 0.07 | 0.07 | 0.04 | 0.03 | 0.01 | 0.00 | 0.00 | 0.01 | -0.01 | -0.02 | -0.01 | 0.01 | -0.00 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.20 | 0.43 | 0.05 |
| 2013 | -0.22 | -0.94 | -1.37 |
| 2014 | 0.48 | 1.84 | 1.42 |
| 2015 | -0.03 | 0.24 | -0.11 |
| 2016 | -0.12 | -0.60 | -0.96 |
| 2017 | -0.23 | -1.04 | -1.45 |
| 2018 | 0.92 | 1.93 | 1.55 |
| 2019 | 0.09 | 0.33 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.08 |
