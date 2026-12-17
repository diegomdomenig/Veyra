# r2_pr3_ivol_term_structure__s5_l63

Minus ln(iv_5 / iv_63 before it): a short volatility burst.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.95** |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -2.25 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.43% |
| long leg / short leg excess return a year | 0.62% / -0.37% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.17 | 0.07 |
| IC t-stat | 2.86 | 0.96 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.06 |
| Sharpe, gross, unsmoothed | 0.12 | 0.02 |
| Sharpe, gross, best half-life | 0.13 | -0.09 |
| Sharpe, net of 5 bps/side | -0.95 | -0.99 |
| best half-life | 20 | 20 |
| style R² | 0.23 | 0.29 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.37 | -0.36 | -0.16 | 0.05 | 0.01 | -0.03 | 0.10 | 0.07 | 0.05 | -0.03 | -0.04 | -0.12 | 0.03 | -0.06 | -0.03 | 0.23 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.10 | 0.12 | -6.39% | 6.28% | 49.9% |
| 2 | -2.83 | 0.11 | -3.79% | 3.69% | 29.3% |
| 5 | -1.95 | 0.06 | -2.74% | 2.58% | 20.5% |
| 10 | -1.37 | 0.08 | -2.03% | 1.90% | 15.1% |
| 20 | -0.95 | 0.13 | -1.48% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.06 | 0.07 | 0.09 | 0.09 | 0.05 | 0.00 | 0.05 | 0.05 | -0.00 | 0.03 | 0.03 | 0.02 | 0.01 | -0.00 | -0.02 | 0.00 | 0.01 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.21 | 1.56 | 0.16 |
| 2013 | 0.54 | -1.11 | -2.68 |
| 2014 | 0.44 | 0.35 | -0.83 |
| 2015 | 0.14 | 1.41 | 0.35 |
| 2016 | 0.16 | -1.35 | -2.43 |
| 2017 | 0.34 | -0.09 | -1.45 |
| 2018 | -0.22 | 0.30 | -0.81 |
| 2019 | -0.15 | -0.59 | -1.74 |
| 2020 | 0.20 | 0.44 | -0.27 |
| 2021 | 0.05 | 0.05 | -0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.08 | 0.20 |
