# r2_pr3_ivol_term_structure__fall

Main score, only where the 21-session residual return is zero or negative.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.49 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year | 0.33% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.13 | -0.10 |
| IC t-stat | -1.49 | -1.03 |
| P&L t-stat, gross, unsmoothed | -1.18 | -1.33 |
| Sharpe, gross, unsmoothed | -0.39 | -0.41 |
| Sharpe, gross, best half-life | 0.08 | 0.04 |
| Sharpe, net of 5 bps/side | -0.29 | -0.33 |
| best half-life | 20 | 20 |
| style R² | 0.52 | 0.34 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | 0.39 | -0.11 | 0.01 | 0.32 | 0.49 | -0.00 | 0.24 | -0.16 | -0.26 | -0.34 | -0.40 | -0.22 | 0.30 | 0.52 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.90 | -0.39 | -5.73% | 4.72% | 37.4% |
| 2 | -0.82 | -0.06 | -1.35% | 1.01% | 8.0% |
| 5 | -0.52 | 0.05 | -0.93% | 0.76% | 6.0% |
| 10 | -0.37 | 0.08 | -0.70% | 0.61% | 4.8% |
| 20 | -0.29 | 0.08 | -0.58% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.19 | -0.16 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 | -0.12 | -0.05 | -0.04 | -0.06 | -0.11 | -0.11 | -0.11 | -0.14 | -0.14 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | -0.61 | -1.16 |
| 2013 | 0.15 | 0.59 | 0.01 |
| 2014 | -0.06 | 0.40 | -0.16 |
| 2015 | -0.24 | 0.12 | -0.21 |
| 2016 | -0.02 | -1.66 | -2.04 |
| 2017 | 0.44 | -0.18 | -0.70 |
| 2018 | -0.43 | 0.47 | 0.07 |
| 2019 | -0.20 | 0.36 | -0.13 |
| 2020 | -0.17 | 1.07 | 0.84 |
| 2021 | -0.79 | -0.33 | -0.63 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | 0.03 | -0.03 |
