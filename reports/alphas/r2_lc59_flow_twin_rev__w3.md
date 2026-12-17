# r2_lc59_flow_twin_rev__w3

Minus own 3-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, best half-life | 0.86 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 16.2% |
| cost-model cost a year | 5.21% |
| long leg / short leg excess return a year | 1.25% / 1.13% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.40 | 0.35 |
| P&L t-stat, gross, unsmoothed | 2.59 | 2.22 |
| Sharpe, gross, unsmoothed | 1.07 | 0.85 |
| Sharpe, gross, best half-life | 0.86 | 0.81 |
| Sharpe, net of 5 bps/side | 0.03 | 0.15 |
| best half-life | 20 | 20 |
| style R² | 0.58 | 0.63 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | -0.02 | -0.10 | 0.07 | 0.24 | -0.43 | -0.50 | -0.09 | -0.31 | 0.17 | 0.27 | 0.18 | 0.11 | -0.07 | 0.58 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.07 | 1.07 | -7.35% | 9.66% | 76.6% |
| 2 | -1.10 | 1.11 | -2.78% | 5.32% | 42.2% |
| 5 | -0.40 | 1.12 | -1.06% | 3.74% | 29.7% |
| 10 | -0.07 | 1.07 | -0.19% | 2.77% | 22.0% |
| 20 | 0.03 | 0.86 | 0.09% | 2.04% | 16.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | -0.07 | -0.07 | 0.03 | 0.08 | 0.06 | -0.07 | 0.00 | 0.04 | 0.14 | 0.01 | -0.02 | -0.00 | 0.04 | 0.00 | -0.10 | -0.11 | -0.19 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 3.00 | 1.80 |
| 2013 | 0.18 | 0.96 | -0.53 |
| 2014 | -0.30 | 0.65 | -0.64 |
| 2015 | 0.11 | -0.84 | -1.98 |
| 2016 | -0.33 | 1.26 | 0.12 |
| 2017 | 0.40 | -0.07 | -1.38 |
| 2018 | 0.37 | -0.16 | -1.21 |
| 2019 | -0.50 | 0.84 | -0.24 |
| 2020 | -0.04 | 1.19 | 0.81 |
| 2021 | -0.10 | 2.00 | 1.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.10 | 0.04 |
