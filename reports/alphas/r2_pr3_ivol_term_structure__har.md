# r2_pr3_ivol_term_structure__har

Minus ln iv_21 above its pooled HAR forecast made 21 sessions earlier.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.89 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year | 0.71% / 0.81% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.15.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.28 | 0.50 |
| IC t-stat | 1.57 | 1.83 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.37 |
| Sharpe, gross, unsmoothed | 0.02 | -0.29 |
| Sharpe, gross, best half-life | 0.89 | 0.43 |
| Sharpe, net of 5 bps/side | 0.18 | 0.18 |
| best half-life | 20 | 20 |
| style R² | 0.23 | 0.87 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.12 | 0.16 | 0.09 | 0.06 | 0.21 | -0.01 | -0.10 | 0.05 | -0.38 | -0.12 | -0.23 | -0.14 | -0.28 | 0.13 | 0.23 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | 0.02 | -3.39% | 3.17% | 25.2% |
| 2 | -1.32 | -0.05 | -2.12% | 1.80% | 14.3% |
| 5 | -0.79 | 0.24 | -1.26% | 1.39% | 11.0% |
| 10 | -0.30 | 0.57 | -0.49% | 1.15% | 9.2% |
| 20 | 0.18 | 0.89 | 0.30% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.19 | 0.26 | 0.21 | 0.18 | 0.20 | 0.17 | 0.17 | 0.22 | 0.28 | 0.29 | 0.33 | 0.31 | 0.36 | 0.30 | 0.28 | 0.24 | 0.20 | 0.16 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2022 | -0.04 | -0.19 | -0.82 |
| 2023 | 0.60 | 2.37 | 1.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.56 | 0.02 |
