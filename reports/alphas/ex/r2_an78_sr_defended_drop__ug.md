# r2_an78_sr_defended_drop__ug

As main, ungated: the shocked names against every other universe name at 0.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.27 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.08 / -0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14030% / 19% / 6163% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.35 |
| residual Sharpe after momentum and reversal | -0.27 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.04 |
| rank IC x 100 | -0.19 | 0.26 |
| IC t-stat | -1.13 | 1.75 |
| P&L t-stat, gross, unsmoothed | -1.63 | -1.09 |
| Sharpe, gross, best-net half-life | 0.00 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.00 | **-0.27** | 0.30 | -0.02 | 0.40 |
| unsmoothed (h0) | -0.51 | -0.56 | 0.19 | -0.08 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | 0.28 | -0.03 | 0.03 | 0.03 | 0.61 | 0.02 | 0.26 | 0.04 | -0.30 | -0.29 | -0.31 | -0.30 | 0.23 | 0.45 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.51 | -3.86% | 2.06% | 16.3% |
| 2 | -1.00 | -0.38 | -2.90% | 1.53% | 12.2% |
| 5 | -0.84 | -0.29 | -2.23% | 1.22% | 9.7% |
| 10 | -0.69 | -0.22 | -1.71% | 0.93% | 7.4% |
| 20 | -0.52 | -0.13 | -1.21% | 0.66% | 5.2% |
| 40 | -0.37 | -0.03 | -0.80% | 0.48% | 3.8% |
| 60 | -0.31 | 0.00 | -0.66% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.18 | -0.19 | -0.17 | -0.14 | -0.17 | -0.19 | -0.23 | -0.20 | -0.23 | -0.26 | -0.26 | -0.33 | -0.46 | -0.50 | -0.47 | -0.49 | -0.49 | -0.50 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.67 | -1.37 | -1.72 | -0.68 | -1.55 | -1.37 | -1.72 |
| 2013 | -0.01 | 0.79 | 0.33 | 1.06 | 0.12 | 0.79 | 0.33 |
| 2014 | -0.90 | 1.29 | 0.94 | 0.25 | -0.50 | 1.29 | 0.94 |
| 2015 | -0.25 | -0.04 | -0.34 | -0.75 | -1.56 | -0.04 | -0.34 |
| 2016 | 0.22 | -0.79 | -1.21 | -1.13 | -2.00 | -0.79 | -1.21 |
| 2017 | 0.05 | 1.02 | 0.66 | -0.92 | -1.67 | 1.02 | 0.66 |
| 2018 | 1.12 | -0.50 | -0.83 | -1.84 | -2.69 | -0.50 | -0.83 |
| 2019 | -0.48 | -0.70 | -1.00 | -0.26 | -1.04 | -0.70 | -1.00 |
| 2020 | -0.74 | -0.02 | -0.25 | -0.99 | -1.50 | -0.02 | -0.25 |
| 2021 | -0.31 | 0.61 | 0.33 | 0.33 | -0.36 | 0.61 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.00

- Top 1% of name-days: -14030% of the gross P&L (19% of the absolute contributions); top 10 names: 6163%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.17% against 0.01%).
- Against the market: long side 0.27% a year (Sharpe 0.20), short side -0.26% (Sharpe -0.16; positive = its names lagged the market); long share 2162%. Raw: long 8.14%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1286% | -0.09% | -0.09 | 0.28 |
| mid | 2294% | 0.16% | 0.14 | 0.33 |
| high | -907% | -0.06% | -0.05 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.098% | 1422.1% | 2517 |
| SOLR@2008-07-24 |  | 0.089% | 1287.7% | 506 |
| PBYI@2012-10-19 | PBYI | 0.069% | 1002.0% | 1951 |
| EXPI@2018-05-21 | EXPI | 0.068% | 991.3% | 293 |
| SAGE@2014-07-18 | SAGE | 0.054% | 782.3% | 1638 |
| FLGT@2016-09-29 | FLGT | -0.053% | -766.3% | 442 |
| CLVS@2011-11-16 | CLVS | 0.050% | 722.4% | 1913 |
| IRTC@2016-10-20 | IRTC | 0.049% | 716.3% | 1048 |
| VNCE@2013-11-22 | VNCE | 0.048% | 689.1% | 188 |
| PI@2016-07-21 | PI | -0.047% | -683.6% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00322 | 295.4% | 0.9527% | 1382.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00464 | -92.8% | 0.4305% | 624.9% | yes |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00584 | -48.6% | 0.2838% | 411.9% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.00577 | 49.0% | 0.2824% | 410.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00499 | -55.0% | 0.2747% | 398.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00507 | -51.9% | 0.2630% | 381.7% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00480 | 51.2% | -0.2458% | -356.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00212 | 114.4% | -0.2424% | -351.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00214 | 112.4% | -0.2400% | -348.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00393 | -60.6% | -0.2383% | -345.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 166% of the gross P&L (39% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -1.66% against -1.56%).
- Against the market: long side -0.24% a year (Sharpe -0.11), short side -1.31% (Sharpe -0.46; positive = its names lagged the market); long share 16%. Raw: long 7.25%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.79% | -0.47 | 0.26 |
| mid | 6% | -0.10% | -0.05 | 0.32 |
| high | 43% | -0.67% | -0.34 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.159% | -10.2% | 506 |
| OCN@2004-01-02 | OCN | 0.128% | -8.2% | 1125 |
| MSTR@2004-01-02 | MSTR | -0.118% | 7.6% | 2483 |
| PLCE@2004-01-02 | PLCE | -0.116% | 7.4% | 2483 |
| TSLA@2010-06-29 | TSLA | 0.114% | -7.3% | 2483 |
| CMG@2006-01-26 | CMG | -0.114% | 7.3% | 2483 |
| GMCR@2004-01-02 |  | 0.111% | -7.1% | 1068 |
| SIG@2004-11-16 | SIG | -0.107% | 6.8% | 2483 |
| GBT@2015-08-12 | GBT | 0.103% | -6.6% | 1266 |
| LBIO@2015-02-26 | IOVA | -0.102% | 6.6% | 912 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01209 | -92.8% | 1.1217% | -7.2% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01204 | 74.6% | -0.8985% | 5.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01183 | 71.9% | 0.8511% | -5.5% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.01874 | 40.2% | -0.7536% | 4.8% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | -0.02000 | -36.2% | 0.7235% | -4.7% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.01404 | -49.5% | 0.6942% | -4.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00795 | 87.0% | 0.6919% | -4.4% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02121 | 31.5% | 0.6670% | -4.3% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01411 | 45.6% | -0.6439% | 4.1% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01263 | -50.7% | -0.6405% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.11 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **94,075**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
