# r2_pm10_jump_mom__on_volconf_rank

Overnight jumps on at least 2x normal dollar volume, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.47** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year | 0.38% / -0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 1.05 | 1.52 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.07 |
| Sharpe, gross, unsmoothed | -0.13 | -0.02 |
| Sharpe, gross, best half-life | -0.07 | 0.11 |
| Sharpe, net of 5 bps/side | -0.47 | -0.27 |
| best half-life | 20 | 20 |
| style R² | 0.43 | 0.44 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.09 | 0.00 | 0.00 | 0.01 | 0.61 | 0.02 | 0.16 | 0.21 | -0.17 | -0.22 | -0.18 | -0.09 | 0.14 | 0.43 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.13 | -1.32% | 0.85% | 6.8% |
| 2 | -0.75 | -0.19 | -1.20% | 0.65% | 5.1% |
| 5 | -0.70 | -0.20 | -1.14% | 0.57% | 4.5% |
| 10 | -0.60 | -0.15 | -1.01% | 0.51% | 4.1% |
| 20 | -0.47 | -0.07 | -0.82% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.07 | 0.08 | 0.09 | 0.06 | 0.05 | 0.05 | 0.05 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.08 | 0.10 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -0.35 | -0.80 |
| 2013 | 0.25 | 1.26 | 0.76 |
| 2014 | 0.13 | -0.58 | -1.07 |
| 2015 | 0.31 | 0.13 | -0.28 |
| 2016 | -0.11 | -2.07 | -2.50 |
| 2017 | 0.24 | 0.72 | 0.27 |
| 2018 | 0.02 | -0.23 | -0.68 |
| 2019 | -0.26 | -0.96 | -1.34 |
| 2020 | -0.32 | -0.81 | -1.15 |
| 2021 | 0.54 | 2.34 | 1.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.14 | 0.10 |
