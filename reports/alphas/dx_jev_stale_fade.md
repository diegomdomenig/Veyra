# dx_jev_stale_fade

Fade stale-news moves: minus the market-model residual on sessions with at least n articles known and fewer than half of them new information by Jev's novelty answer (all-stale sessions with 3+ articles, the catalogue's rule, are too rare: 0.2 a day) [n=1, rank].

Family D, catalogue idea NW3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0085 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.65** |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -1.25% |
| daily turnover | 12.6% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year | 0.39% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | 0.01 | 0.02 | -0.02 | 0.03 | -0.13 | -0.09 | -0.05 | -0.01 | 0.08 | 0.05 | 0.01 | 0.03 | -0.00 | 0.03 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.81 | 0.08 | -21.65% | 21.84% | 173.4% |
| 2 | -2.17 | 0.27 | -7.23% | 7.88% | 62.5% |
| 5 | -1.28 | 0.44 | -3.22% | 4.09% | 32.4% |
| 10 | -0.83 | 0.45 | -1.78% | 2.48% | 19.7% |
| 20 | -0.65 | 0.30 | -1.25% | 1.58% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.14 | 0.08 | -0.42 | -0.28 | 0.17 | -0.29 | -0.23 | -0.21 | 0.14 | 0.00 | -0.05 | -0.01 | 0.11 | 0.09 | 0.15 | -0.07 | 0.10 | 0.04 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.58 | -0.47 | -1.57 |
| 2013 | 0.88 | 0.78 | -0.21 |
| 2014 | 0.76 | 0.94 | -0.26 |
| 2015 | -0.39 | -0.13 | -1.15 |
| 2016 | 0.18 | 1.25 | 0.42 |
| 2017 | -0.08 | 2.01 | 1.14 |
| 2018 | -0.79 | -2.34 | -3.24 |
| 2019 | -0.48 | 0.31 | -0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.19 | -0.16 |
