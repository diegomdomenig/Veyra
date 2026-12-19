# r2_an33_pt_rev_net_of_price__small

As main, ranks 1,001-2,000 only.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.43 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.48 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 32% / 64% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 5.0% |
| cost-model cost a year | 3.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 1.69% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.52 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.31 | 0.49 |
| residual Sharpe after momentum and reversal | 0.43 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.63 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.26 | 0.36 |
| P&L t-stat, gross, unsmoothed | 0.96 | 1.55 |
| Sharpe, gross, best-net half-life | 0.35 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.35 | **0.43** | -0.28 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.31 | 0.32 | -0.21 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | -0.02 | 0.01 | 0.02 | -0.00 | -0.19 | -0.02 | -0.08 | -0.07 | 0.03 | 0.10 | 0.07 | 0.08 | -0.01 | 0.05 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.31 | 0.04% | 2.45% | 19.5% |
| 2 | 0.04 | 0.25 | 0.37% | 1.49% | 11.8% |
| 5 | -0.04 | 0.14 | -0.28% | 1.14% | 9.1% |
| 10 | 0.03 | 0.19 | 0.26% | 0.91% | 7.2% |
| 20 | 0.13 | 0.27 | 0.86% | 0.74% | 5.9% |
| 40 | 0.22 | 0.35 | 1.40% | 0.62% | 5.0% |
| 60 | 0.15 | 0.28 | 0.91% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.04 | -0.00 | -0.02 | 0.04 | 0.03 | 0.06 | 0.02 | 0.02 | -0.01 | 0.08 | 0.04 | 0.01 | 0.06 | 0.07 | 0.11 | 0.12 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.37 | -0.54 | -0.27 | -0.62 | -0.37 | -0.54 |
| 2013 | 0.08 | 0.61 | 0.37 | -0.49 | -1.05 | 0.61 | 0.37 |
| 2014 | 0.13 | 0.72 | 0.59 | 1.65 | 1.35 | 0.72 | 0.59 |
| 2015 | -0.07 | -0.91 | -1.06 | 0.22 | -0.08 | -0.91 | -1.06 |
| 2016 | -0.24 | 0.40 | 0.29 | -0.69 | -0.97 | 0.40 | 0.29 |
| 2017 | -0.05 | 1.23 | 1.13 | 0.58 | 0.37 | 1.23 | 1.13 |
| 2018 | -0.07 | 0.54 | 0.45 | 0.93 | 0.70 | 0.54 | 0.45 |
| 2019 | 0.10 | 0.69 | 0.54 | -0.43 | -0.81 | 0.69 | 0.54 |
| 2020 | 0.01 | 0.13 | -0.10 | 2.02 | 1.55 | 0.13 | -0.10 |
| 2021 | -0.10 | 0.29 | 0.06 | 0.18 | -0.32 | 0.29 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.35

- Top 1% of name-days: 63% of the gross P&L (32% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 2.75% against 2.26%).
- Against the market: long side 0.55% a year (Sharpe 0.09), short side 1.69% (Sharpe 0.25; positive = its names lagged the market); long share 25%. Raw: long 8.09%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.38% | 0.11 | 0.40 |
| mid | 101% | 2.28% | 0.46 | 0.46 |
| high | -18% | -0.40% | -0.13 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.625% | 27.6% | 472 |
| CWEI@2004-01-02 |  | 0.617% | 27.3% | 1340 |
| ANAB@2017-01-26 | ANAB | 0.574% | 25.4% | 969 |
| AVII@2004-01-02 | SRPT | -0.494% | -21.8% | 1246 |
| GTHX@2017-05-17 | GTHX | 0.361% | 16.0% | 834 |
| MRTX@2013-07-15 | MRTX | 0.275% | 12.2% | 681 |
| PBYI@2012-10-19 | PBYI | -0.273% | -12.1% | 903 |
| ESPR@2013-06-26 | ESPR | 0.269% | 11.9% | 1612 |
| RLYP@2013-11-15 |  | -0.255% | -11.3% | 118 |
| SPWRA@2008-09-30 | SPWR | -0.245% | -10.8% | 2086 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.02645 | 145.0% | -3.8337% | -17.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03532 | -92.8% | 3.2765% | 14.5% | yes |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.04148 | -61.6% | 2.5572% | 11.3% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.08621 | -27.6% | 2.3811% | 10.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01204 | 170.8% | -2.0564% | -9.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.02520 | -74.4% | -1.8739% | -8.3% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.03168 | 59.0% | -1.8676% | -8.3% |  |
| 2018-06-29 | XLRN@2013-09-19 | XLRN | 0.04259 | 42.8% | 1.8225% | 8.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.03516 | 51.2% | -1.8018% | -8.0% |  |
| 2016-03-14 | TDSC@2004-01-02 | DDD | 0.06748 | 25.1% | 1.6943% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 57% of the gross P&L (23% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 2.43% against 2.73%).
- Against the market: long side 2.80% a year (Sharpe 0.34), short side -0.08% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 10.00%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.26% | 0.05 | 0.35 |
| mid | 75% | 2.03% | 0.29 | 0.45 |
| high | 16% | 0.44% | 0.10 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATW@2004-01-02 | ATW | -0.629% | -23.1% | 237 |
| AERI@2013-10-25 | AERI | -0.583% | -21.4% | 425 |
| GBT@2015-08-12 | GBT | 0.510% | 18.7% | 281 |
| SPWRA@2008-09-30 | SPWR | -0.477% | -17.5% | 557 |
| TSRO@2012-06-28 | TSRO | 0.476% | 17.5% | 151 |
| MMR@2004-01-02 | MMR | 0.390% | 14.3% | 7 |
| FEYE@2013-09-20 | MNDT | -0.387% | -14.2% | 337 |
| RGNX@2015-09-17 | RGNX | -0.386% | -14.2% | 453 |
| ATRA@2014-10-16 | ATRA | -0.368% | -13.5% | 283 |
| NCMI@2007-02-08 | NCMI | 0.365% | 13.4% | 287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.06964 | -61.6% | 4.2929% | 15.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.04289 | 87.0% | 3.7310% | 13.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.03419 | -92.8% | 3.1718% | 11.6% | yes |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.05698 | 50.0% | -2.8510% | -10.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01663 | 170.8% | -2.8392% | -10.4% |  |
| 2016-08-05 | PTCT@2013-06-20 | PTCT | -0.10067 | 27.6% | -2.7772% | -10.2% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.06143 | 44.9% | 2.7576% | 10.1% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.09959 | -27.6% | 2.7509% | 10.1% |  |
| 2016-11-04 | HDP@2014-12-12 | HDP | 0.11215 | 22.1% | 2.4751% | 9.1% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.08947 | -26.1% | 2.3322% | 8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.11 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **91,849**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
