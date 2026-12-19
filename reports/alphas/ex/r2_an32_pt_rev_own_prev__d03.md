# r2_an32_pt_rev_own_prev__d03

As main on revisions with |dT| >= 0.03 only.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 26% / 26% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.99% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.41 |
| residual Sharpe after momentum and reversal | 0.48 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.49 |
| rank IC x 100 | 0.27 | 0.30 |
| IC t-stat | 3.31 | 3.00 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.41 |
| Sharpe, gross, best-net half-life | 0.55 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.48** | 0.91 | -0.04 | 0.72 |
| unsmoothed (h0) | 0.55 | 0.54 | 0.76 | -0.19 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.14 | 0.05 | -0.06 | -0.03 | 0.81 | 0.01 | 0.35 | 0.17 | -0.34 | -0.34 | -0.26 | -0.24 | 0.25 | 0.71 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.55 | 1.31% | 1.63% | 12.9% |
| 2 | 0.18 | 0.42 | 1.00% | 1.13% | 9.0% |
| 5 | 0.17 | 0.38 | 0.92% | 0.92% | 7.3% |
| 10 | 0.18 | 0.37 | 0.98% | 0.75% | 6.0% |
| 20 | 0.28 | 0.45 | 1.46% | 0.60% | 4.8% |
| 40 | 0.38 | 0.53 | 1.88% | 0.49% | 3.9% |
| 60 | 0.41 | 0.55 | 1.99% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.27 | 0.24 | 0.23 | 0.23 | 0.25 | 0.23 | 0.23 | 0.24 | 0.25 | 0.25 | 0.26 | 0.27 | 0.27 | 0.27 | 0.27 | 0.28 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.91 | 0.74 | 0.52 | 0.07 | 0.91 | 0.74 |
| 2013 | 0.48 | 1.62 | 1.42 | 1.63 | 1.15 | 1.62 | 1.42 |
| 2014 | 0.20 | 1.10 | 0.90 | 1.48 | 1.06 | 1.10 | 0.90 |
| 2015 | 0.37 | 1.20 | 1.06 | 1.59 | 1.27 | 1.20 | 1.06 |
| 2016 | -0.09 | -1.43 | -1.59 | -0.59 | -0.92 | -1.43 | -1.59 |
| 2017 | -0.05 | 1.17 | 1.01 | 0.29 | 0.04 | 1.17 | 1.01 |
| 2018 | 0.38 | 0.79 | 0.65 | 0.84 | 0.47 | 0.79 | 0.65 |
| 2019 | -0.04 | -0.98 | -1.11 | -0.10 | -0.45 | -0.98 | -1.11 |
| 2020 | 0.51 | 0.60 | 0.49 | 0.29 | 0.03 | 0.60 | 0.49 |
| 2021 | 0.61 | 1.43 | 1.27 | 0.73 | 0.31 | 1.43 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -26% of the gross P&L (26% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 2.80% against 2.68%).
- Against the market: long side 2.09% a year (Sharpe 0.59), short side 0.63% (Sharpe 0.20; positive = its names lagged the market); long share 77%. Raw: long 9.93%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.22% | -0.14 | 0.18 |
| mid | 68% | 1.82% | 0.79 | 0.33 |
| high | 40% | 1.08% | 0.38 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.216% | -8.1% | 425 |
| INHX@2004-06-04 |  | 0.187% | 7.0% | 40 |
| AMD@2004-01-02 | AMD | 0.171% | 6.4% | 1532 |
| FOSL@2004-01-02 | FOSL | -0.157% | -5.9% | 2053 |
| TDSC@2004-01-02 | DDD | 0.155% | 5.8% | 2434 |
| SQ@2015-11-19 | SQ | 0.120% | 4.5% | 1279 |
| AXON@2015-06-11 | AXON | 0.115% | 4.3% | 88 |
| VSI@2009-10-28 | VSI | 0.115% | 4.3% | 1469 |
| NVDA@2004-01-02 | NVDA | 0.112% | 4.2% | 2517 |
| AAVL@2014-07-31 | ADVM | 0.107% | 4.0% | 620 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01265 | 140.1% | 1.7719% | 6.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01443 | 87.7% | -1.2656% | -4.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00588 | 145.0% | 0.8527% | 3.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.02380 | -35.5% | 0.8449% | 3.2% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.02934 | -27.6% | 0.8103% | 3.0% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01539 | 52.5% | -0.8079% | -3.0% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.02119 | 37.0% | 0.7838% | 2.9% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.01208 | -57.0% | 0.6882% | 2.6% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01351 | 50.0% | -0.6761% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00552 | 120.1% | -0.6632% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 8% of the gross P&L (23% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.89% against 3.19%).
- Against the market: long side 2.64% a year (Sharpe 0.66), short side 0.57% (Sharpe 0.13; positive = its names lagged the market); long share 82%. Raw: long 10.50%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.37% | -0.15 | 0.15 |
| mid | 34% | 1.09% | 0.36 | 0.31 |
| high | 77% | 2.47% | 0.62 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.454% | 14.2% | 252 |
| ALNY@2004-05-28 | ALNY | 0.412% | 12.9% | 997 |
| ZYNE@2015-08-05 | ZYNE | -0.393% | -12.3% | 126 |
| SM@2004-01-02 | SM | 0.296% | 9.3% | 906 |
| ATW@2004-01-02 | ATW | -0.281% | -8.8% | 429 |
| AMD@2004-01-02 | AMD | 0.217% | 6.8% | 1051 |
| SHOP@2015-05-21 | SHOP | 0.210% | 6.6% | 914 |
| NCMI@2007-02-08 | NCMI | 0.205% | 6.4% | 278 |
| FOSL@2004-01-02 | FOSL | -0.201% | -6.3% | 386 |
| TROX@2012-06-18 | TROX | 0.199% | 6.2% | 135 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.10053 | -35.5% | 3.5691% | 11.2% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.06047 | 51.7% | 3.1266% | 9.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03613 | 73.9% | 2.6682% | 8.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.04393 | 52.5% | -2.3067% | -7.2% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.10382 | 21.2% | -2.2023% | -6.9% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.16719 | 11.0% | 1.8364% | 5.8% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.05308 | -34.1% | -1.8088% | -5.7% |  |
| 2017-09-01 | ESPR@2013-06-26 | ESPR | 0.25952 | 6.8% | 1.7592% | 5.5% |  |
| 2017-08-24 | ZYNE@2015-08-05 | ZYNE | -0.21377 | 7.5% | -1.6042% | -5.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01125 | 140.1% | 1.5763% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.23 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **91,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
