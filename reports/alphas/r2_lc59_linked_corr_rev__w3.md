# r2_lc59_linked_corr_rev__w3

Contrast: minus own 3-session residual move vs correlated peers inside its SIC2.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.05 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year | 0.71% / 0.23% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 1.05 | 0.90 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.77 |
| Sharpe, gross, unsmoothed | 1.28 | 1.03 |
| Sharpe, gross, best half-life | 0.43 | 0.47 |
| Sharpe, net of 5 bps/side | -0.45 | -0.22 |
| best half-life | 20 | 20 |
| style R² | 0.58 | 0.69 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.30 | -0.04 | -0.08 | 0.06 | 0.20 | -0.54 | -0.41 | -0.21 | -0.28 | 0.21 | 0.33 | 0.21 | 0.12 | -0.14 | 0.58 | -1.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.17 | 1.28 | -6.98% | 9.55% | 75.8% |
| 2 | -1.46 | 0.95 | -2.75% | 4.29% | 34.1% |
| 5 | -0.82 | 0.86 | -1.62% | 3.05% | 24.2% |
| 10 | -0.53 | 0.70 | -1.09% | 2.28% | 18.1% |
| 20 | -0.45 | 0.43 | -1.00% | 1.69% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | -0.08 | -0.12 | -0.04 | 0.04 | -0.06 | -0.10 | -0.08 | 0.07 | 0.10 | 0.06 | -0.06 | -0.10 | -0.03 | -0.01 | -0.02 | -0.11 | -0.18 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 1.82 | 0.73 |
| 2013 | 0.31 | 0.53 | -0.81 |
| 2014 | -0.09 | -0.14 | -1.34 |
| 2015 | 0.11 | -1.46 | -2.37 |
| 2016 | -0.19 | 1.53 | 0.38 |
| 2017 | 0.59 | 0.40 | -0.85 |
| 2018 | 0.14 | -0.27 | -1.43 |
| 2019 | -0.33 | -0.00 | -0.92 |
| 2020 | 0.31 | 1.09 | 0.64 |
| 2021 | -0.33 | 0.49 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | 0.11 |
