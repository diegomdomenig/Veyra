# r2_ea19_streak_break__fade21

EA19 reversed (overreaction to the break): the first miss after K >= 4 beats scores +min(K, 8)/8, the first beat after K >= 3 misses -min(K, 8)/8, from the release's known session; held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.23** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.23 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.26 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 33% / 10% |
| rank IC (1 session ahead), mean | -0.0086 |
| IC information ratio, annualised | -1.40 |
| IC t-stat (Newey-West, 10 lags) | -1.81 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0066 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 1.69% |
| daily turnover | 8.2% |
| cost-model cost a year | 3.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.98% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.19 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.83 | 0.77 |
| residual Sharpe after momentum and reversal | 1.23 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.21 |
| rank IC x 100 | -0.86 | -0.37 |
| IC t-stat | -1.81 | -0.74 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.17 |
| Sharpe, gross, best-net half-life | 1.23 | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.77 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.23 | **1.23** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.83 | 0.83 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.28 | -0.01 | -0.14 | 0.02 | 0.02 | 0.00 | 0.03 | 0.09 | 0.02 | 0.10 | 0.24 | 0.15 | -0.08 | 0.13 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.83 | 0.18% | 1.70% | 13.5% |
| 2 | 0.35 | 0.93 | 0.83% | 1.21% | 9.6% |
| 5 | 0.72 | 1.23 | 1.69% | 1.03% | 8.2% |
| 10 | 0.64 | 1.12 | 1.44% | 0.88% | 7.0% |
| 20 | 0.59 | 0.93 | 1.30% | 0.50% | 3.9% |
| 40 | 0.47 | 0.80 | 0.94% | 0.41% | 3.3% |
| 60 | 0.31 | 0.64 | 0.59% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.86 | -0.76 | -0.90 | -0.70 | -0.54 | -0.64 | -0.49 | -0.24 | -0.02 | -0.13 | -0.23 | -0.11 | -0.07 | -0.76 | -0.92 | -0.89 | -0.95 | -0.73 | -0.52 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.35 | 0.90 | 0.35 | 0.18 | -0.65 | 0.90 | 0.35 |
| 2023 | -1.39 | 1.52 | 1.05 | 1.40 | 0.70 | 1.52 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.23

- Top 1% of name-days: 120% of the gross P&L (33% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.73% against 2.90%).
- Against the market: long side 2.98% a year (Sharpe 1.40), short side -0.09% (Sharpe -0.04; positive = its names lagged the market); long share 103%. Raw: long 4.43%, short -1.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 2.10% | 1.58 | 0.24 |
| mid | 46% | 1.33% | 0.99 | 0.24 |
| high | -18% | -0.53% | -0.36 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.431% | -14.9% | 355 |
| RETA@2016-05-26 | RETA | 0.276% | 9.5% | 319 |
| APPY@2007-08-28 | RIOT | 0.254% | 8.8% | 315 |
| SGRY@2015-10-01 | SGRY | -0.208% | -7.2% | 359 |
| CUTR@2004-03-31 | CUTR | 0.208% | 7.2% | 323 |
| ACCD@2020-07-02 | ACCD | -0.207% | -7.2% | 359 |
| MXL@2010-03-24 | MXL | 0.207% | 7.1% | 359 |
| X@2004-01-02 | X | 0.197% | 6.8% | 359 |
| ZIM@2021-01-28 | ZIM | -0.191% | -6.6% | 356 |
| SMCI@2007-03-29 | SMCI | 0.181% | 6.2% | 262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.01251 | 81.7% | -1.0223% | -17.8% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.01406 | -50.6% | 0.7118% | 12.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00256 | 198.9% | 0.5097% | 8.9% |  |
| 2023-05-02 | FCBP@2004-01-02 | PACW | -0.01697 | -27.8% | 0.4716% | 8.2% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | -0.00515 | -53.6% | 0.2761% | 4.8% |  |
| 2023-02-02 | ADS@2004-01-02 | BFH | -0.01696 | 15.4% | -0.2615% | -4.5% |  |
| 2023-09-15 | PTCT@2013-06-20 | PTCT | -0.00799 | -29.8% | 0.2378% | 4.1% |  |
| 2022-01-28 | FLWS@2004-01-02 | FLWS | 0.01876 | 12.0% | 0.2258% | 3.9% |  |
| 2022-05-02 | ARC@2004-02-12 | HTH | 0.01178 | 18.6% | 0.2186% | 3.8% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00498 | -43.1% | -0.2144% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 228% of the gross P&L (38% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.53% against 2.01%).
- Against the market: long side 2.04% a year (Sharpe 0.92), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 7.68%, short -5.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.86% | 1.32 | 0.18 |
| mid | 26% | 0.53% | 0.34 | 0.19 |
| high | -19% | -0.38% | -0.28 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.485% | 24.1% | 249 |
| MARA@2014-07-28 | MARA | -0.295% | -14.7% | 275 |
| CHPT@2021-03-01 | CHPT | -0.257% | -12.7% | 227 |
| APPY@2007-08-28 | RIOT | 0.237% | 11.8% | 245 |
| ACCD@2020-07-02 | ACCD | -0.231% | -11.4% | 279 |
| SMTC@2004-01-02 | SMTC | -0.224% | -11.1% | 279 |
| SSP@2004-01-02 | SSP | 0.217% | 10.8% | 279 |
| TGI@2004-01-02 | TGI | -0.190% | -9.4% | 279 |
| SMCI@2007-03-29 | SMCI | 0.186% | 9.2% | 202 |
| ZYME@2017-04-28 | ZYME | 0.176% | 8.7% | 279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00574 | 198.9% | 1.1425% | 28.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00852 | 81.7% | -0.6963% | -17.4% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.01030 | -50.6% | 0.5213% | 13.0% |  |
| 2023-05-02 | FCBP@2004-01-02 | PACW | -0.01494 | -27.8% | 0.4152% | 10.4% |  |
| 2023-04-03 | NINE@2018-01-19 | NINE | 0.02998 | 11.5% | 0.3451% | 8.6% |  |
| 2023-03-31 | MARA@2014-07-28 | MARA | -0.02910 | 11.4% | -0.3308% | -8.3% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | -0.00552 | -53.6% | 0.2958% | 7.4% |  |
| 2023-06-08 | AFRM@2021-01-13 | AFRM | -0.01614 | 16.4% | -0.2641% | -6.6% |  |
| 2022-06-15 | WIX@2013-11-06 | WIX | 0.02348 | 11.0% | 0.2593% | 6.5% |  |
| 2023-09-08 | CHPT@2021-03-01 | CHPT | 0.02804 | -9.1% | -0.2541% | -6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.96 | -0.64 | -0.79 |

## Trials

Trials in this window, every evaluation counted: **3,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
