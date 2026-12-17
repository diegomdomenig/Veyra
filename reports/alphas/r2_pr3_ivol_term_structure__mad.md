# r2_pr3_ivol_term_structure__mad

Minus ln of the ratio of mean absolute residuals (21 vs 252 before it).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.40** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year | 0.39% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.10 | 0.22 |
| IC t-stat | 1.37 | 2.92 |
| P&L t-stat, gross, unsmoothed | -0.34 | -0.41 |
| Sharpe, gross, unsmoothed | -0.11 | -0.12 |
| Sharpe, gross, best half-life | 0.03 | 0.01 |
| Sharpe, net of 5 bps/side | -0.40 | -0.40 |
| best half-life | 20 | 20 |
| style R² | 0.54 | 0.37 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.14 | 0.41 | -0.07 | 0.01 | 0.31 | 0.46 | 0.01 | 0.26 | -0.23 | -0.26 | -0.32 | -0.44 | -0.22 | 0.31 | 0.54 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | -0.11 | -3.23% | 2.79% | 22.2% |
| 2 | -1.12 | -0.08 | -1.85% | 1.46% | 11.6% |
| 5 | -0.76 | -0.00 | -1.36% | 1.11% | 8.8% |
| 10 | -0.54 | 0.04 | -1.07% | 0.89% | 7.1% |
| 20 | -0.40 | 0.03 | -0.87% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.03 | 0.06 | 0.08 | 0.06 | 0.05 | 0.05 | 0.04 | 0.02 | -0.01 | -0.02 | -0.00 | 0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | -0.92 | -1.67 |
| 2013 | 0.06 | 0.26 | -0.56 |
| 2014 | 0.20 | 0.49 | -0.18 |
| 2015 | 0.08 | 0.29 | -0.11 |
| 2016 | 0.10 | -2.69 | -3.18 |
| 2017 | 0.30 | 0.02 | -0.60 |
| 2018 | 0.01 | 0.95 | 0.39 |
| 2019 | 0.05 | -0.60 | -1.26 |
| 2020 | 0.60 | 1.62 | 1.39 |
| 2021 | -0.50 | -0.86 | -1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.28 | 0.07 |
