# r2_fs88_line_item_withdrawal__is_h252

Income-statement withdrawals (cogs, gross profit, op income, R&D, SG&A) of the last 252 sessions (10-Ks against two 10-Ks, for the look-back cap).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.04 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -286% / 32% / 171% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0164 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | 0.20 |
| residual Sharpe after momentum and reversal | 0.16 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.04 |
| rank IC x 100 | -0.19 | -0.05 |
| IC t-stat | -0.66 | -0.18 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.24 |
| Sharpe, gross, best-net half-life | 0.15 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.03 |
| best-net half-life | 60 | 20 |
| style R² | 0.09 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.16** | -0.06 | 0.06 | 0.03 |
| unsmoothed (h0) | 0.06 | 0.08 | -0.07 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.05 | 0.03 | -0.06 | -0.01 | -0.14 | -0.12 | 0.01 | -0.08 | -0.10 | -0.16 | -0.03 | -0.07 | 0.09 | 0.09 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.06 | -0.52% | 0.45% | 3.6% |
| 2 | -0.21 | 0.01 | -0.62% | 0.40% | 3.2% |
| 5 | -0.18 | 0.04 | -0.52% | 0.38% | 3.0% |
| 10 | -0.13 | 0.08 | -0.38% | 0.37% | 2.9% |
| 20 | -0.11 | 0.10 | -0.32% | 0.35% | 2.8% |
| 40 | -0.12 | 0.10 | -0.32% | 0.34% | 2.7% |
| 60 | -0.08 | 0.15 | -0.21% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.22 | -0.30 | -0.21 | -0.18 | -0.09 | -0.12 | -0.12 | -0.06 | -0.05 | -0.06 | -0.13 | -0.01 | -0.06 | 0.04 | 0.04 | 0.02 | 0.03 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.33 | -0.15 | -0.39 | 0.22 | -0.02 | -0.15 | -0.39 |
| 2023 | -0.06 | 0.44 | 0.22 | -0.09 | -0.33 | 0.44 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: -286% of the gross P&L (32% of the absolute contributions); top 10 names: 171%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.11% against 0.37%).
- Against the market: long side 0.72% a year (Sharpe 0.58), short side -0.32% (Sharpe -0.13; positive = its names lagged the market); long share 182%. Raw: long 1.62%, short -1.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 295% | 1.09% | 0.62 | 0.30 |
| mid | 384% | 1.42% | 0.95 | 0.33 |
| high | -578% | -2.14% | -1.15 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.834% | 225.7% | 378 |
| SZI@2004-05-12 | XPO | -0.709% | -192.1% | 501 |
| EBS@2006-11-15 | EBS | 0.634% | 171.8% | 419 |
| NINE@2018-01-19 | NINE | 0.459% | 124.3% | 81 |
| LC@2014-12-11 | LC | 0.372% | 100.7% | 501 |
| GE@2004-01-02 | GE | -0.360% | -97.5% | 501 |
| HURN@2004-10-13 | HURN | -0.315% | -85.4% | 501 |
| FMCI@2018-09-12 | TTCF | 0.305% | 82.7% | 189 |
| TPH@2013-01-31 | TPH | -0.302% | -81.7% | 501 |
| PETQ@2017-07-21 | PETQ | -0.286% | -77.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.01157 | -67.2% | 0.7773% | 105.9% |  |
| 2022-11-09 | EBS@2006-11-15 | EBS | -0.00955 | -34.9% | 0.3332% | 45.4% |  |
| 2023-05-05 | EVA@2015-04-29 | EVA | -0.01162 | 28.5% | -0.3316% | -45.2% |  |
| 2022-03-02 | JWN@2004-01-02 | JWN | -0.00860 | 37.8% | -0.3253% | -44.3% |  |
| 2023-11-01 | ASTE@2004-01-02 | ASTE | -0.01256 | -22.2% | 0.2789% | 38.0% |  |
| 2022-03-09 | NTRA@2015-07-02 | NTRA | -0.00836 | -32.8% | 0.2740% | 37.3% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | -0.00873 | -31.1% | 0.2718% | 37.0% |  |
| 2022-11-10 | PETQ@2017-07-21 | PETQ | -0.00741 | 36.4% | -0.2696% | -36.7% |  |
| 2023-08-29 | APPY@2007-08-28 | RIOT | -0.01527 | 17.3% | -0.2636% | -35.9% |  |
| 2023-07-28 | HURN@2004-10-13 | HURN | -0.01416 | 18.1% | -0.2565% | -34.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -976% of the gross P&L (38% of the absolute contributions); top 10 names: -200%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.38% against 0.18%).
- Against the market: long side 0.30% a year (Sharpe 0.20), short side -0.10% (Sharpe -0.04; positive = its names lagged the market); long share 153%. Raw: long 1.21%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 260% | 0.48% | 0.23 | 0.30 |
| mid | 859% | 1.59% | 0.82 | 0.34 |
| high | -1020% | -1.88% | -0.93 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.958% | 519.2% | 378 |
| SZI@2004-05-12 | XPO | -0.782% | -423.6% | 501 |
| MARA@2014-07-28 | MARA | 0.586% | 317.7% | 481 |
| ADS@2004-01-02 | BFH | 0.467% | 252.9% | 501 |
| HURN@2004-10-13 | HURN | -0.461% | -249.8% | 501 |
| EBS@2006-11-15 | EBS | 0.436% | 236.1% | 419 |
| MSGE@2020-04-20 | SPHR | -0.433% | -234.7% | 501 |
| FOUR@2020-06-05 | FOUR | -0.428% | -232.0% | 501 |
| AVII@2004-01-02 | SRPT | -0.383% | -207.7% | 501 |
| ISIS@2004-01-02 | IONS | -0.329% | -178.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.01573 | -67.2% | 1.0566% | 288.0% |  |
| 2023-05-05 | EVA@2015-04-29 | EVA | -0.01574 | 28.5% | -0.4491% | -122.4% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | -0.01473 | 25.7% | -0.3785% | -103.2% |  |
| 2023-11-01 | ASTE@2004-01-02 | ASTE | -0.01694 | -22.2% | 0.3762% | 102.5% |  |
| 2022-03-02 | JWN@2004-01-02 | JWN | -0.00957 | 37.8% | -0.3621% | -98.7% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | -0.00907 | 39.9% | -0.3613% | -98.5% |  |
| 2022-11-09 | EBS@2006-11-15 | EBS | -0.00969 | -34.9% | 0.3377% | 92.0% |  |
| 2022-11-10 | PETQ@2017-07-21 | PETQ | -0.00928 | 36.4% | -0.3376% | -92.0% |  |
| 2023-07-28 | HURN@2004-10-13 | HURN | -0.01842 | 18.1% | -0.3337% | -90.9% |  |
| 2022-07-19 | MARA@2014-07-28 | MARA | -0.00997 | 32.2% | -0.3208% | -87.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.21 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **3,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
