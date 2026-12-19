# r2_an78_sr_defended_drop

Analysts defend a stock after a sharp fall (Benzinga analyst items): shock day d with z[d] = ar[d] / sigma[d] <= -3; per distinct broker with an item on the company known in d .. d+2, D = a downgrade, a target cut of 15%+ or a cut of unknown size, F = an upgrade or a maintained / no-action item with the target held or raised; def = (F - D) / (F + D + 1), DECAY(def, d+3, 21) on the shocked line; gated z.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 24% / 147% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.21 |
| residual Sharpe after momentum and reversal | -0.11 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.07 |
| rank IC x 100 | 0.01 | -0.00 |
| IC t-stat | 0.30 | -0.00 |
| P&L t-stat, gross, unsmoothed | -1.17 | -0.67 |
| Sharpe, gross, best-net half-life | 0.06 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.11** | 0.27 | -0.01 | 0.23 |
| unsmoothed (h0) | -0.36 | -0.38 | 0.22 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.21 | -0.03 | 0.03 | 0.04 | 0.46 | 0.01 | 0.22 | 0.03 | -0.23 | -0.23 | -0.26 | -0.24 | 0.18 | 0.26 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.36 | -6.89% | 4.01% | 31.8% |
| 2 | -0.59 | -0.21 | -4.01% | 2.35% | 18.7% |
| 5 | -0.54 | -0.21 | -3.09% | 1.61% | 12.8% |
| 10 | -0.59 | -0.27 | -2.53% | 1.11% | 8.8% |
| 20 | -0.50 | -0.20 | -1.66% | 0.74% | 5.9% |
| 40 | -0.31 | -0.03 | -0.86% | 0.52% | 4.2% |
| 60 | -0.21 | 0.06 | -0.53% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.02 | 0.01 | 0.02 | 0.03 | -0.01 | 0.01 | 0.02 | 0.02 | 0.02 | -0.01 | 0.03 | -0.03 | -0.02 | -0.03 | -0.06 | -0.07 | -0.05 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | -1.27 | -1.57 | -0.17 | -0.85 | -1.27 | -1.57 |
| 2013 | 0.02 | 0.09 | -0.31 | -0.81 | -1.72 | 0.09 | -0.31 |
| 2014 | 0.07 | 1.77 | 1.49 | 0.62 | 0.24 | 1.77 | 1.49 |
| 2015 | 0.04 | -0.64 | -0.90 | -1.72 | -2.23 | -0.64 | -0.90 |
| 2016 | -0.28 | -0.44 | -0.74 | -0.96 | -1.68 | -0.44 | -0.74 |
| 2017 | -0.13 | 0.76 | 0.49 | -1.62 | -2.23 | 0.76 | 0.49 |
| 2018 | -0.15 | 0.73 | 0.44 | -0.91 | -1.59 | 0.73 | 0.44 |
| 2019 | 0.14 | -0.20 | -0.46 | -0.03 | -0.77 | -0.20 | -0.46 |
| 2020 | 0.17 | -0.39 | -0.63 | -0.31 | -0.83 | -0.39 | -0.63 |
| 2021 | 0.11 | 0.35 | 0.10 | 1.39 | 0.85 | 0.35 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -1% of the gross P&L (24% of the absolute contributions); top 10 names: 147%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.07% against 0.16%).
- Against the market: long side 0.34% a year (Sharpe 0.16), short side -0.19% (Sharpe -0.09; positive = its names lagged the market); long share 223%. Raw: long 8.21%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.12% | 0.11 | 0.22 |
| mid | 97% | 0.16% | 0.11 | 0.33 |
| high | -74% | -0.12% | -0.07 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.204% | 125.4% | 270 |
| PBYI@2012-10-19 | PBYI | -0.126% | -77.7% | 1845 |
| TSLA@2010-06-29 | TSLA | 0.121% | 74.1% | 2505 |
| ENDP@2004-01-02 | ENDP | -0.111% | -68.2% | 1865 |
| ETSY@2015-04-16 | ETSY | 0.082% | 50.2% | 1296 |
| PTCT@2013-06-20 | PTCT | -0.081% | -49.8% | 1473 |
| SAGE@2014-07-18 | SAGE | 0.080% | 49.4% | 1081 |
| MFRM@2011-11-18 |  | -0.078% | -48.0% | 960 |
| VNCE@2013-11-22 | VNCE | 0.075% | 45.8% | 133 |
| CSTM@2013-05-23 | CSTM | 0.074% | 45.5% | 449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01188 | -92.8% | 1.1016% | 67.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00264 | 295.4% | -0.7810% | -48.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00370 | 193.5% | 0.7159% | 44.0% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01376 | 49.0% | 0.6738% | 41.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01163 | -55.0% | 0.6398% | 39.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01238 | 51.2% | -0.6346% | -39.0% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01200 | -51.9% | 0.6224% | 38.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01182 | 52.5% | 0.6204% | 38.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00523 | 114.4% | -0.5976% | -36.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00753 | 67.6% | 0.5088% | 31.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 83% of the gross P&L (16% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -2.79% against -2.63%).
- Against the market: long side -0.77% a year (Sharpe -0.14), short side -1.84% (Sharpe -0.29; positive = its names lagged the market); long share 30%. Raw: long 6.61%, short -9.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.68% | -0.17 | 0.20 |
| mid | 69% | -1.81% | -0.43 | 0.33 |
| high | 5% | -0.13% | -0.03 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FXCM@2010-12-02 | FXCM | -0.649% | 24.6% | 25 |
| SOLR@2008-07-24 | GTAT | 0.604% | -23.0% | 44 |
| EB@2018-09-20 | EB | 0.471% | -17.9% | 40 |
| VRX@2004-01-02 | BHC | -0.458% | 17.4% | 182 |
| MDV@2006-03-15 | MDVN | 0.329% | -12.5% | 84 |
| ICPT@2012-10-11 | ICPT | -0.304% | 11.5% | 211 |
| TK@2004-01-02 | TK | 0.294% | -11.2% | 63 |
| MRVL@2004-01-02 | MRVL | 0.270% | -10.3% | 227 |
| MBLY@2014-08-01 | MBLY | -0.245% | 9.3% | 60 |
| LBIO@2015-02-26 | IOVA | -0.242% | 9.2% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.09588 | -92.8% | 8.8941% | -33.8% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.11086 | 45.6% | -5.0581% | 19.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.07923 | 51.2% | -4.0606% | 15.4% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.33043 | 9.5% | 3.1548% | -12.0% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.09422 | 33.0% | -3.1139% | 11.8% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.10923 | -21.0% | -2.2896% | 8.7% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.06391 | 35.7% | -2.2821% | 8.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02510 | 87.0% | 2.1839% | -8.3% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | 0.11296 | 17.9% | 2.0227% | -7.7% |  |
| 2021-04-16 | THLD@2005-02-04 | MTEM | 0.29556 | -6.8% | -2.0021% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.03 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **93,851**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
