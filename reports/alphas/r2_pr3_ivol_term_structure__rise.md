# r2_pr3_ivol_term_structure__rise

Main score, only where the 21-session residual return is positive.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.21 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.85 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year | 0.72% / -0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.06 | -0.11 |
| IC t-stat | -0.28 | -0.46 |
| P&L t-stat, gross, unsmoothed | -1.21 | -1.57 |
| Sharpe, gross, unsmoothed | -0.85 | -1.04 |
| Sharpe, gross, best half-life | -0.03 | 0.15 |
| Sharpe, net of 5 bps/side | -0.45 | -0.18 |
| best half-life | 20 | 20 |
| style R² | 0.38 | 0.26 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.18 | 0.33 | 0.01 | 0.12 | 0.36 | -0.10 | -0.09 | 0.15 | -0.42 | -0.14 | -0.29 | -0.24 | -0.35 | 0.16 | 0.38 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.25 | -0.85 | -6.61% | 4.64% | 36.8% |
| 2 | -1.34 | -0.52 | -2.15% | 1.07% | 8.5% |
| 5 | -0.85 | -0.21 | -1.42% | 0.82% | 6.5% |
| 10 | -0.53 | 0.00 | -0.92% | 0.67% | 5.3% |
| 20 | -0.45 | -0.03 | -0.86% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.06 | 0.02 | -0.02 | -0.03 | -0.08 | -0.05 | -0.01 | -0.03 | 0.08 | 0.04 | 0.11 | 0.13 | 0.14 | 0.06 | 0.09 | 0.03 | -0.02 | -0.11 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2022 | -0.55 | -0.74 | -1.10 |
| 2023 | 0.44 | 1.11 | 0.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.07 | -0.10 |
