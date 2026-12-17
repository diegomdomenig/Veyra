# r2_pr3_ivol_term_structure__s63_l252

Minus ln(iv_63 / iv_252 before it): a slow rise.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.36% / -0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.10 | 0.17 |
| IC t-stat | -1.15 | 2.07 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.18 |
| Sharpe, gross, unsmoothed | -0.11 | -0.06 |
| Sharpe, gross, best half-life | -0.04 | -0.05 |
| Sharpe, net of 5 bps/side | -0.35 | -0.40 |
| best half-life | 20 | 20 |
| style R² | 0.53 | 0.25 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.48 | -0.12 | 0.02 | 0.38 | 0.41 | -0.03 | 0.24 | -0.25 | -0.27 | -0.31 | -0.45 | -0.20 | 0.32 | 0.53 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.11 | -1.90% | 1.42% | 11.3% |
| 2 | -0.54 | -0.09 | -1.14% | 0.69% | 5.5% |
| 5 | -0.45 | -0.08 | -0.94% | 0.53% | 4.2% |
| 10 | -0.39 | -0.05 | -0.80% | 0.45% | 3.5% |
| 20 | -0.35 | -0.04 | -0.72% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.12 | -0.11 | -0.11 | -0.13 | -0.12 | -0.12 | -0.13 | -0.12 | -0.12 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.10 | -0.10 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.30 | -0.93 | -1.43 |
| 2013 | -0.11 | 0.75 | 0.27 |
| 2014 | -0.28 | -0.36 | -0.84 |
| 2015 | 0.01 | -0.42 | -0.73 |
| 2016 | -0.20 | -1.80 | -2.15 |
| 2017 | -0.05 | -0.30 | -0.72 |
| 2018 | 0.24 | -0.04 | -0.36 |
| 2019 | -0.20 | -0.45 | -0.89 |
| 2020 | 0.49 | 1.64 | 1.44 |
| 2021 | -0.65 | -0.49 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | 0.01 | -0.02 |
