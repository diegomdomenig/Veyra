# r2_pr3_ivol_term_structure__rise_xrev

The rise score after removing the 5- and 21-session returns among the rising names.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | 0.48% / -0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.24 | 0.24 |
| IC t-stat | 2.66 | 2.66 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.92 |
| Sharpe, gross, unsmoothed | 0.15 | 0.32 |
| Sharpe, gross, best half-life | -0.04 | -0.04 |
| Sharpe, net of 5 bps/side | -0.44 | -0.46 |
| best half-life | 20 | 20 |
| style R² | 0.48 | 0.33 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.43 | -0.12 | -0.01 | 0.36 | 0.45 | -0.06 | 0.25 | -0.16 | -0.24 | -0.30 | -0.36 | -0.19 | 0.32 | 0.48 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.75 | 0.15 | -4.98% | 5.01% | 39.7% |
| 2 | -1.04 | -0.18 | -1.59% | 1.06% | 8.4% |
| 5 | -0.72 | -0.09 | -1.18% | 0.78% | 6.2% |
| 10 | -0.55 | -0.05 | -0.95% | 0.62% | 4.9% |
| 20 | -0.44 | -0.04 | -0.81% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.19 | 0.16 | 0.15 | 0.13 | 0.10 | 0.08 | 0.10 | 0.05 | 0.05 | 0.06 | 0.00 | 0.04 | 0.07 | 0.04 | 0.04 | 0.02 | 0.06 | 0.07 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | -0.58 | -1.15 |
| 2013 | 0.05 | -0.46 | -1.06 |
| 2014 | 0.31 | 0.15 | -0.47 |
| 2015 | 0.26 | 0.82 | 0.41 |
| 2016 | 0.27 | -1.66 | -2.11 |
| 2017 | 0.09 | -0.60 | -1.13 |
| 2018 | 0.33 | 0.54 | 0.04 |
| 2019 | -0.01 | -1.54 | -2.11 |
| 2020 | 0.89 | 1.55 | 1.31 |
| 2021 | -0.08 | -0.66 | -0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.32 | 0.12 |
