# r2_pr3_ivol_term_structure__s10_l126

Minus ln(iv_10 / iv_126 before it).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year | 0.68% / -0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 1.73 | 0.98 |
| P&L t-stat, gross, unsmoothed | 0.54 | 0.23 |
| Sharpe, gross, unsmoothed | 0.17 | 0.07 |
| Sharpe, gross, best half-life | 0.11 | 0.07 |
| Sharpe, net of 5 bps/side | -0.59 | -0.57 |
| best half-life | 20 | 20 |
| style R² | 0.32 | 0.25 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.17 | 0.27 | -0.06 | 0.02 | 0.28 | 0.24 | -0.01 | 0.16 | -0.25 | -0.12 | -0.22 | -0.24 | -0.16 | 0.15 | 0.32 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.87 | 0.17 | -3.75% | 3.72% | 29.5% |
| 2 | -1.79 | 0.03 | -2.42% | 2.22% | 17.6% |
| 5 | -1.29 | 0.02 | -1.89% | 1.66% | 13.2% |
| 10 | -0.88 | 0.07 | -1.40% | 1.26% | 10.0% |
| 20 | -0.59 | 0.11 | -1.00% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.02 | 0.04 | 0.05 | 0.01 | 0.01 | -0.02 | -0.01 | -0.01 | -0.06 | -0.07 | -0.06 | -0.06 | -0.04 | -0.01 | -0.02 | -0.01 | 0.00 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.92 | -0.07 |
| 2013 | 0.12 | -0.54 | -1.69 |
| 2014 | 0.32 | 0.65 | -0.32 |
| 2015 | 0.09 | 0.69 | -0.12 |
| 2016 | -0.00 | -1.29 | -2.03 |
| 2017 | 0.33 | -0.30 | -1.23 |
| 2018 | -0.08 | 0.86 | -0.12 |
| 2019 | -0.10 | -1.11 | -2.02 |
| 2020 | 0.32 | 1.04 | 0.64 |
| 2021 | -0.07 | -0.37 | -0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.06 | 0.11 |
