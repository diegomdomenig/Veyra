# r2_pm10_jump_mom__w126

Jumps of the last six months (t-126..t-3).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | 0.15% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 0.75 | 1.11 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.39 |
| Sharpe, gross, unsmoothed | -0.04 | -0.13 |
| Sharpe, gross, best half-life | 0.11 | 0.00 |
| Sharpe, net of 5 bps/side | -0.17 | -0.21 |
| best half-life | 20 | 20 |
| style R² | 0.62 | 0.66 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.19 | -0.00 | -0.01 | -0.00 | 0.73 | 0.06 | 0.19 | 0.17 | -0.23 | -0.29 | -0.31 | -0.15 | 0.16 | 0.62 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.04 | -1.05% | 0.72% | 5.7% |
| 2 | -0.37 | -0.03 | -0.84% | 0.53% | 4.2% |
| 5 | -0.33 | -0.01 | -0.74% | 0.46% | 3.6% |
| 10 | -0.26 | 0.04 | -0.58% | 0.41% | 3.2% |
| 20 | -0.17 | 0.11 | -0.37% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.09 | 0.07 | 0.07 | 0.06 | 0.07 | 0.09 | 0.07 | 0.07 | 0.08 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.10 | 0.12 | 0.14 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | 0.26 | -0.06 |
| 2013 | 0.30 | 1.21 | 0.82 |
| 2014 | 0.10 | 0.73 | 0.39 |
| 2015 | 0.47 | 0.01 | -0.23 |
| 2016 | -0.55 | -2.06 | -2.40 |
| 2017 | 0.29 | 0.50 | 0.22 |
| 2018 | 0.40 | 0.58 | 0.30 |
| 2019 | -0.18 | -0.53 | -0.82 |
| 2020 | -0.22 | -0.37 | -0.58 |
| 2021 | 0.15 | 1.10 | 0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.03 | 0.19 |
