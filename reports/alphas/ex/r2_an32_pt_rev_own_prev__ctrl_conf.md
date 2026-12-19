# r2_an32_pt_rev_own_prev__ctrl_conf

Contrast: as main on revisions already confirmed by 15:30 of k (sign(dT) * z1530[k] >= 0.66).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 29% / 74% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 2.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.42% / -0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.27 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.39 | 0.14 |
| residual Sharpe after momentum and reversal | 0.25 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.33 |
| rank IC x 100 | 0.22 | 0.27 |
| IC t-stat | 3.46 | 3.42 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.46 |
| Sharpe, gross, best-net half-life | 0.42 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.16 |
| best-net half-life | 60 | 20 |
| style R² | 0.61 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.25** | 0.86 | -0.05 | 0.61 |
| unsmoothed (h0) | 0.39 | 0.36 | 0.73 | -0.24 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.12 | 0.07 | -0.05 | -0.05 | 0.74 | 0.03 | 0.34 | 0.16 | -0.32 | -0.32 | -0.24 | -0.24 | 0.24 | 0.61 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.39 | 0.79% | 1.77% | 14.0% |
| 2 | 0.13 | 0.34 | 0.86% | 1.19% | 9.5% |
| 5 | 0.18 | 0.36 | 1.15% | 0.95% | 7.6% |
| 10 | 0.20 | 0.36 | 1.28% | 0.78% | 6.2% |
| 20 | 0.27 | 0.42 | 1.70% | 0.62% | 4.9% |
| 40 | 0.28 | 0.42 | 1.41% | 0.48% | 3.8% |
| 60 | 0.29 | 0.42 | 1.42% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.22 | 0.21 | 0.23 | 0.23 | 0.22 | 0.22 | 0.24 | 0.23 | 0.23 | 0.22 | 0.24 | 0.23 | 0.26 | 0.23 | 0.25 | 0.23 | 0.25 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.30 | 0.12 | -0.77 | -1.19 | 0.30 | 0.12 |
| 2013 | 0.33 | 1.02 | 0.83 | 0.93 | 0.49 | 1.02 | 0.83 |
| 2014 | 0.13 | 1.58 | 1.37 | 2.23 | 1.88 | 1.58 | 1.37 |
| 2015 | 0.45 | 0.91 | 0.79 | 1.04 | 0.73 | 0.91 | 0.79 |
| 2016 | 0.01 | -1.03 | -1.17 | 0.15 | -0.12 | -1.03 | -1.17 |
| 2017 | -0.25 | 1.32 | 1.17 | 0.55 | 0.40 | 1.32 | 1.17 |
| 2018 | 0.38 | 0.35 | 0.23 | -0.94 | -1.33 | 0.35 | 0.23 |
| 2019 | 0.19 | -0.60 | -0.73 | 0.47 | 0.12 | -0.60 | -0.73 |
| 2020 | 0.40 | 0.42 | 0.32 | 0.14 | -0.11 | 0.42 | 0.32 |
| 2021 | 0.32 | 1.03 | 0.87 | 0.08 | -0.32 | 1.03 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -64% of the gross P&L (29% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 2.37% against 2.10%).
- Against the market: long side 2.42% a year (Sharpe 0.66), short side -0.31% (Sharpe -0.09; positive = its names lagged the market); long share 115%. Raw: long 10.28%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.63% | -0.39 | 0.17 |
| mid | 72% | 1.50% | 0.61 | 0.31 |
| high | 59% | 1.23% | 0.39 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.339% | 16.1% | 2517 |
| SQ@2015-11-19 | SQ | 0.287% | 13.6% | 1278 |
| TDSC@2004-01-02 | DDD | 0.233% | 11.1% | 2434 |
| FOSL@2004-01-02 | FOSL | -0.201% | -9.6% | 2053 |
| TGTX@2013-05-30 | TGTX | 0.161% | 7.7% | 1446 |
| AMD@2004-01-02 | AMD | 0.155% | 7.4% | 1410 |
| SNTA@2007-02-06 | MDGL | 0.153% | 7.3% | 1277 |
| VNCE@2013-11-22 | VNCE | 0.149% | 7.1% | 187 |
| MU@2004-01-02 | MU | 0.145% | 6.9% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.128% | 6.1% | 1002 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.02123 | 145.0% | 3.0777% | 14.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.02116 | 87.7% | -1.8565% | -8.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01017 | 88.3% | -0.8981% | -4.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.01773 | 50.0% | -0.8869% | -4.2% |  |
| 2018-03-13 | SNTA@2007-02-06 | MDGL | 0.07552 | -10.9% | -0.8221% | -3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00688 | 112.4% | -0.7732% | -3.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00664 | 114.4% | -0.7593% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00413 | 171.6% | -0.7092% | -3.4% |  |
| 2018-03-27 | SNTA@2007-02-06 | MDGL | 0.07184 | -8.5% | -0.6099% | -2.9% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.02687 | 21.4% | -0.5755% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -6% of the gross P&L (22% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.65% against 2.80%).
- Against the market: long side 3.47% a year (Sharpe 0.78), short side -0.67% (Sharpe -0.12; positive = its names lagged the market); long share 124%. Raw: long 10.95%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -1.08% | -0.41 | 0.14 |
| mid | 43% | 1.21% | 0.37 | 0.28 |
| high | 95% | 2.66% | 0.48 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.815% | 29.1% | 66 |
| OMER@2009-10-08 | OMER | -0.424% | -15.2% | 64 |
| SOLR@2008-07-24 |  | 0.402% | 14.4% | 189 |
| PTCT@2013-06-20 | PTCT | -0.337% | -12.0% | 234 |
| FOSL@2004-01-02 | FOSL | -0.314% | -11.2% | 315 |
| NCMI@2007-02-08 | NCMI | 0.297% | 10.6% | 154 |
| MU@2004-01-02 | MU | 0.289% | 10.3% | 1447 |
| AMD@2004-01-02 | AMD | 0.283% | 10.1% | 642 |
| CLVS@2011-11-16 | CLVS | 0.282% | 10.1% | 198 |
| FSLR@2006-11-17 | FSLR | 0.281% | 10.0% | 884 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.27801 | -35.5% | 9.8703% | 35.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.06439 | 73.9% | 4.7558% | 17.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02525 | -92.8% | 2.3422% | 8.4% | yes |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.08503 | -26.1% | 2.2165% | 7.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01924 | 114.4% | -2.2005% | -7.9% |  |
| 2017-04-10 | SPWRA@2008-09-30 | SPWR | -0.14040 | 14.3% | -2.0024% | -7.2% |  |
| 2017-11-02 | FNSR@2004-01-02 | FNSR | -0.13615 | -14.2% | 1.9353% | 6.9% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | -0.09030 | 16.2% | -1.4625% | -5.2% |  |
| 2015-03-17 | ESPR@2013-06-26 | ESPR | 0.04938 | 29.2% | 1.4412% | 5.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02813 | 50.0% | -1.4078% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.22 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **91,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
