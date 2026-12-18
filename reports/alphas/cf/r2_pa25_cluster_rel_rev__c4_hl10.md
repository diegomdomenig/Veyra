# r2_pa25_cluster_rel_rev__c4_hl10

__c4 with the half-life capped at 10 sessions.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.27 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.10 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 10% / -7% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.53% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.73 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.32 | 0.24 |
| residual Sharpe after momentum and reversal | 1.27 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.74 |
| rank IC x 100 | -0.27 | -0.28 |
| IC t-stat | -1.35 | -1.35 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.39 |
| Sharpe, gross, best-net half-life | 0.93 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.24 |
| best-net half-life | 20 | 20 |
| style R² | 0.41 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.05 | **1.27** | -0.14 | 0.16 | 0.29 |
| unsmoothed (h0) | 0.32 | 0.30 | -0.05 | 0.26 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.32 | 0.01 | -0.04 | -0.01 | 0.38 | -0.50 | -0.17 | 0.07 | -0.39 | 0.06 | 0.02 | -0.10 | -0.05 | 0.05 | 0.41 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 0.32 | -5.66% | 6.09% | 48.4% |
| 2 | -0.79 | 0.75 | -1.59% | 2.86% | 22.7% |
| 5 | -0.40 | 0.78 | -0.76% | 2.01% | 16.0% |
| 10 | 0.12 | 1.05 | 0.23% | 1.52% | 12.1% |
| 20 | 0.28 | 0.93 | 0.56% | 1.05% | 8.4% |
| 40 | -0.18 | 0.28 | -0.38% | 0.72% | 5.7% |
| 60 | -0.26 | 0.14 | -0.55% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.16 | -0.19 | -0.16 | -0.00 | -0.01 | -0.03 | 0.00 | -0.04 | 0.04 | 0.12 | 0.19 | 0.12 | 0.10 | 0.10 | 0.13 | -0.03 | -0.01 | 0.09 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.36 | 1.09 | 0.23 | -0.06 | -2.90 | 0.33 | -0.27 |
| 2023 | -0.19 | 1.01 | -0.01 | 0.76 | -2.42 | 1.66 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.05

- Top 1% of name-days: 122% of the gross P&L (10% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.01% against 2.00%).
- Against the market: long side 2.25% a year (Sharpe 1.92), short side -0.23% (Sharpe -0.16; positive = its names lagged the market); long share 111%. Raw: long 3.18%, short -1.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.83% | 0.87 | 0.29 |
| mid | 16% | 0.31% | 0.30 | 0.33 |
| high | 43% | 0.86% | 0.84 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 0.290% | 14.5% | 30 |
| RETA@2016-05-26 | RETA | -0.205% | -10.2% | 110 |
| TPTX@2019-04-17 | TPTX | -0.140% | -7.0% | 24 |
| TWOU@2014-03-28 | TWOU | 0.105% | 5.2% | 185 |
| KRTX@2019-06-28 | KRTX | 0.098% | 4.9% | 41 |
| SIVB@2004-01-02 |  | -0.096% | -4.8% | 226 |
| AFRM@2021-01-13 | AFRM | -0.095% | -4.8% | 218 |
| OMCL@2004-01-02 | OMCL | -0.090% | -4.5% | 216 |
| AVYA@2018-01-17 | AVYA | -0.089% | -4.4% | 38 |
| AMC@2013-12-18 | AMC | 0.088% | 4.4% | 333 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00231 | 259.7% | 0.6005% | 15.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00176 | 198.9% | -0.3501% | -8.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00183 | 118.4% | -0.2169% | -5.4% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00245 | 71.8% | 0.1760% | 4.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00091 | 124.8% | 0.1133% | 2.8% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00109 | 87.8% | -0.0958% | -2.4% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00111 | 82.8% | 0.0922% | 2.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00204 | 44.9% | -0.0915% | -2.3% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | 0.00216 | 42.0% | 0.0909% | 2.3% |  |
| 2022-11-02 | OMCL@2004-01-02 | OMCL | 0.00251 | -34.5% | -0.0867% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 237% of the gross P&L (9% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.25% against 0.68%).
- Against the market: long side 2.82% a year (Sharpe 1.80), short side -2.14% (Sharpe -1.19; positive = its names lagged the market); long share 416%. Raw: long 3.75%, short -3.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.62% | 0.52 | 0.27 |
| mid | -62% | -0.42% | -0.34 | 0.32 |
| high | 70% | 0.48% | 0.39 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 0.351% | 51.6% | 9 |
| MARA@2014-07-28 | MARA | -0.188% | -27.7% | 215 |
| AFRM@2021-01-13 | AFRM | -0.181% | -26.6% | 118 |
| RUN@2015-08-05 | RUN | 0.161% | 23.8% | 317 |
| CSIQ@2006-11-09 | CSIQ | 0.148% | 21.8% | 392 |
| NET@2019-09-13 | NET | 0.126% | 18.6% | 213 |
| CLB@2004-01-02 | CLB | 0.121% | 17.8% | 176 |
| SWN@2004-01-02 | SWN | 0.118% | 17.4% | 301 |
| CFLT@2021-06-24 | CFLT | 0.117% | 17.3% | 244 |
| TEAM@2015-12-10 | TEAM | -0.117% | -17.2% | 272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00276 | 259.7% | 0.7173% | 53.1% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00339 | 44.9% | -0.1525% | -11.3% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00249 | 58.8% | 0.1466% | 10.9% |  |
| 2022-02-22 | ARM@2004-01-02 | MTOR | -0.00318 | 43.8% | -0.1392% | -10.3% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00317 | 39.9% | 0.1265% | 9.4% |  |
| 2023-06-29 | GBX@2004-01-02 | GBX | -0.00379 | 31.8% | -0.1207% | -8.9% |  |
| 2023-06-06 | GTLB@2021-10-14 | GTLB | 0.00379 | 31.2% | 0.1181% | 8.7% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00159 | 71.8% | 0.1140% | 8.4% |  |
| 2023-05-02 | CHGG@2013-11-13 | CHGG | -0.00234 | -48.4% | 0.1134% | 8.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00135 | 81.7% | 0.1106% | 8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.49 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **3,886**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
