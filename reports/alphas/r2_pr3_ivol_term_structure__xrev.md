# r2_pr3_ivol_term_structure__xrev

Main score after removing the 5- and 21-session returns, cross-sectionally.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | 0.12 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year | 0.48% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.07 | 0.13 |
| IC t-stat | 0.95 | 1.83 |
| P&L t-stat, gross, unsmoothed | -0.01 | 0.23 |
| Sharpe, gross, unsmoothed | -0.00 | 0.08 |
| Sharpe, gross, best half-life | 0.12 | 0.21 |
| Sharpe, net of 5 bps/side | -0.37 | -0.35 |
| best half-life | 20 | 20 |
| style R² | 0.48 | 0.23 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.45 | -0.12 | 0.00 | 0.40 | 0.38 | -0.06 | 0.22 | -0.27 | -0.22 | -0.26 | -0.36 | -0.20 | 0.28 | 0.48 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | -0.00 | -2.67% | 2.41% | 19.1% |
| 2 | -1.12 | -0.04 | -1.69% | 1.38% | 10.9% |
| 5 | -0.77 | 0.06 | -1.24% | 1.08% | 8.6% |
| 10 | -0.52 | 0.12 | -0.91% | 0.87% | 6.9% |
| 20 | -0.37 | 0.12 | -0.70% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | -0.00 | 0.04 | 0.08 | 0.05 | 0.04 | 0.04 | 0.01 | 0.01 | -0.01 | -0.02 | -0.02 | -0.01 | -0.03 | -0.02 | -0.04 | -0.04 | -0.04 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | -0.02 | -0.72 |
| 2013 | 0.08 | 0.03 | -0.75 |
| 2014 | 0.15 | 0.54 | -0.21 |
| 2015 | -0.11 | 0.17 | -0.36 |
| 2016 | 0.19 | -1.55 | -2.09 |
| 2017 | 0.35 | -0.11 | -0.76 |
| 2018 | -0.04 | 0.60 | 0.01 |
| 2019 | 0.01 | -0.02 | -0.71 |
| 2020 | 0.44 | 1.44 | 1.15 |
| 2021 | -0.47 | -0.61 | -0.92 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.18 | 0.04 |
