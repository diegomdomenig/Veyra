# r2_pr3_ivol_term_structure__up

Minus max(R(21, 252), 0): only a volatility rise is penalised.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | -0.0047 / -2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year | 0.38% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.00 | 0.15 |
| IC t-stat | -0.02 | 1.61 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.06 |
| Sharpe, gross, unsmoothed | 0.03 | 0.02 |
| Sharpe, gross, best half-life | 0.18 | 0.24 |
| Sharpe, net of 5 bps/side | -0.33 | -0.25 |
| best half-life | 20 | 20 |
| style R² | 0.48 | 0.25 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.45 | -0.11 | 0.02 | 0.35 | 0.38 | -0.01 | 0.25 | -0.32 | -0.25 | -0.28 | -0.42 | -0.19 | 0.28 | 0.48 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.03 | -2.49% | 2.30% | 18.2% |
| 2 | -1.13 | -0.10 | -1.88% | 1.46% | 11.6% |
| 5 | -0.82 | 0.01 | -1.41% | 1.17% | 9.3% |
| 10 | -0.53 | 0.13 | -0.97% | 0.96% | 7.6% |
| 20 | -0.33 | 0.18 | -0.66% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.06 | -0.08 | -0.05 | -0.03 | -0.10 | -0.04 | -0.07 | -0.06 | -0.07 | -0.09 | -0.10 | -0.09 | -0.10 | -0.11 | -0.10 | -0.12 | -0.14 | -0.16 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.81 | 0.34 | -0.37 |
| 2013 | 0.14 | 0.94 | 0.09 |
| 2014 | -0.14 | 0.38 | -0.40 |
| 2015 | 0.09 | 0.17 | -0.35 |
| 2016 | 0.47 | -1.70 | -2.25 |
| 2017 | 0.20 | 0.41 | -0.31 |
| 2018 | -0.08 | 0.03 | -0.60 |
| 2019 | -0.07 | -0.66 | -1.44 |
| 2020 | 0.53 | 1.68 | 1.39 |
| 2021 | -0.37 | -0.71 | -1.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.17 | -0.00 |
