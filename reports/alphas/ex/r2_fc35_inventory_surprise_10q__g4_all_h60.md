# r2_fc35_inventory_surprise_10q__g4_all_h60

__g4_h60 without the SIC or inventory / assets filter (every name with the G4 form); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 5.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.41 |
| residual Sharpe after momentum and reversal | 0.31 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.40 |
| rank IC x 100 | 0.32 | 0.34 |
| IC t-stat | 4.74 | 4.82 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.23 |
| Sharpe, gross, best-net half-life | 0.34 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.03 |
| best-net half-life | 60 | 10 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.31** | 0.24 | 0.00 | 0.32 |
| unsmoothed (h0) | 0.48 | 0.31 | 0.24 | 0.00 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.03 | -0.03 | 0.01 | 0.01 | 0.48 | -0.03 | 0.10 | 0.15 | -0.20 | -0.20 | -0.07 | -0.09 | 0.32 | 0.34 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.48 | -0.37% | 1.02% | 8.1% |
| 2 | -0.10 | 0.40 | -0.19% | 0.71% | 5.7% |
| 5 | -0.01 | 0.40 | -0.01% | 0.55% | 4.4% |
| 10 | 0.02 | 0.37 | 0.04% | 0.44% | 3.5% |
| 20 | 0.02 | 0.33 | 0.05% | 0.37% | 2.9% |
| 40 | 0.04 | 0.33 | 0.09% | 0.33% | 2.6% |
| 60 | 0.06 | 0.34 | 0.12% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.29 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.29 | 0.29 | 0.29 | 0.28 | 0.29 | 0.29 | 0.28 | 0.29 | 0.29 | 0.30 | 0.27 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.08 | 0.16 | 1.08 | 0.16 | 1.04 | 0.67 |
| 2013 | 0.15 | -0.22 | -1.20 | -0.22 | -1.20 | -0.12 | -0.53 |
| 2014 | 0.40 | 0.99 | 0.06 | 0.99 | 0.06 | 1.03 | 0.66 |
| 2015 | 0.89 | 1.87 | 1.16 | 1.87 | 1.16 | 1.71 | 1.41 |
| 2016 | 0.02 | -1.68 | -2.39 | -1.68 | -2.39 | -1.44 | -1.75 |
| 2017 | 0.72 | 2.31 | 1.45 | 2.31 | 1.45 | 1.67 | 1.34 |
| 2018 | 0.32 | 0.88 | 0.12 | 0.88 | 0.12 | 0.18 | -0.14 |
| 2019 | 0.06 | 0.17 | -0.51 | 0.17 | -0.51 | -0.25 | -0.51 |
| 2020 | -0.04 | -0.79 | -1.20 | -0.79 | -1.20 | -0.95 | -1.16 |
| 2021 | 0.40 | 1.68 | 1.07 | 1.68 | 1.07 | 1.82 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -51% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.86% against 0.91%).
- Against the market: long side 0.63% a year (Sharpe 0.39), short side 0.25% (Sharpe 0.17; positive = its names lagged the market); long share 71%. Raw: long 8.51%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.05% | 0.05 | 0.33 |
| mid | 60% | 0.54% | 0.52 | 0.32 |
| high | 34% | 0.31% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVCR@2015-10-02 | NVCR | 0.069% | 7.6% | 995 |
| BLNK@2018-02-14 | BLNK | -0.063% | -6.9% | 290 |
| PLCE@2004-01-02 | PLCE | -0.059% | -6.5% | 2258 |
| SPWRA@2008-09-30 | SPWR | 0.055% | 6.1% | 2155 |
| SOLR@2008-07-24 |  | 0.055% | 6.1% | 371 |
| UCTT@2004-03-25 | UCTT | 0.054% | 5.9% | 1066 |
| TLRY@2018-07-19 | TLRY | 0.050% | 5.6% | 487 |
| GKOS@2015-06-25 | GKOS | -0.049% | -5.4% | 1203 |
| GME@2004-01-02 | GME | -0.048% | -5.3% | 2087 |
| RUN@2015-08-05 | RUN | -0.047% | -5.2% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00233 | 172.2% | 0.4010% | 4.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00221 | 146.0% | 0.3233% | 3.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00238 | 130.0% | 0.3097% | 3.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00251 | 97.6% | 0.2448% | 2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00222 | 103.9% | -0.2311% | -2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00243 | -92.8% | 0.2250% | 2.5% | yes |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00362 | 55.5% | -0.2005% | -2.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00213 | 92.5% | 0.1971% | 2.2% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00409 | 47.5% | -0.1945% | -2.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00209 | -82.8% | -0.1727% | -1.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.42 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **86,571**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
