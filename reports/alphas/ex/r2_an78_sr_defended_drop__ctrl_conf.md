# r2_an78_sr_defended_drop__ctrl_conf

Contrast: as muted on the verdicts the price has already followed (sign(def) * move >= 0), DECAY 21.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.27 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 30% / 88% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.21 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.32 | -0.38 |
| residual Sharpe after momentum and reversal | 0.29 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.16 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.13 | -0.55 |
| P&L t-stat, gross, unsmoothed | -0.89 | -1.13 |
| Sharpe, gross, best-net half-life | 0.37 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.17 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.37 | **0.29** | 0.28 | -0.05 | 0.15 |
| unsmoothed (h0) | -0.32 | -0.27 | 0.14 | -0.22 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.12 | -0.03 | 0.02 | -0.04 | 0.38 | 0.03 | 0.18 | 0.05 | -0.13 | -0.17 | -0.20 | -0.18 | 0.12 | 0.17 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.32 | -6.74% | 3.99% | 31.7% |
| 2 | -0.58 | -0.23 | -4.37% | 2.42% | 19.2% |
| 5 | -0.29 | -0.01 | -1.95% | 1.61% | 12.8% |
| 10 | -0.22 | 0.03 | -1.17% | 1.09% | 8.6% |
| 20 | 0.07 | 0.30 | 0.32% | 0.75% | 5.9% |
| 40 | 0.14 | 0.37 | 0.45% | 0.52% | 4.1% |
| 60 | 0.13 | 0.37 | 0.37% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | -0.00 | -0.03 | -0.04 | -0.03 | -0.01 | 0.01 | 0.02 | -0.00 | -0.02 | -0.00 | -0.04 | -0.03 | -0.04 | 0.04 | 0.02 | 0.03 | 0.01 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.80 | -1.07 | 0.46 | -0.24 | -0.80 | -1.07 |
| 2013 | 0.05 | 0.65 | 0.30 | 0.03 | -0.76 | 0.65 | 0.30 |
| 2014 | -0.17 | 2.06 | 1.84 | 0.40 | -0.02 | 2.06 | 1.84 |
| 2015 | 0.40 | 0.73 | 0.51 | -0.63 | -1.12 | 0.73 | 0.51 |
| 2016 | -0.00 | 0.50 | 0.22 | 1.70 | 1.09 | 0.50 | 0.22 |
| 2017 | -0.23 | 0.85 | 0.63 | -2.44 | -3.10 | 0.85 | 0.63 |
| 2018 | 0.08 | -0.14 | -0.40 | -0.08 | -0.69 | -0.14 | -0.40 |
| 2019 | -0.05 | -0.39 | -0.63 | -0.05 | -0.67 | -0.39 | -0.63 |
| 2020 | 0.06 | -0.53 | -0.73 | -0.56 | -0.96 | -0.53 | -0.73 |
| 2021 | -0.12 | 0.73 | 0.53 | -1.80 | -2.11 | 0.73 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.37

- Top 1% of name-days: 67% of the gross P&L (30% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.82% against 1.21%).
- Against the market: long side 1.46% a year (Sharpe 0.59), short side -0.26% (Sharpe -0.10; positive = its names lagged the market); long share 122%. Raw: long 9.33%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.63% | 0.40 | 0.22 |
| mid | 28% | 0.34% | 0.18 | 0.32 |
| high | 20% | 0.24% | 0.10 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.331% | 27.3% | 174 |
| CCXI@2012-02-08 | CCXI | 0.216% | 17.8% | 166 |
| PENN@2004-01-02 | PENN | 0.148% | 12.2% | 2125 |
| ZYNE@2015-08-05 | ZYNE | 0.132% | 10.8% | 337 |
| HRIw@2016-06-20 | HRI | 0.128% | 10.5% | 450 |
| PCG@2004-01-02 | PCG | 0.115% | 9.5% | 2230 |
| RNT@2004-01-02 | PRG | 0.108% | 8.9% | 2340 |
| DKS@2004-01-02 | DKS | -0.108% | -8.9% | 2218 |
| CMG@2006-01-26 | CMG | -0.104% | -8.6% | 2309 |
| PTCT@2013-06-20 | PTCT | 0.103% | 8.5% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01934 | -92.8% | 1.7939% | 14.8% | yes |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02470 | 52.5% | 1.2969% | 10.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01113 | 96.0% | 1.0681% | 8.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01805 | -55.0% | 0.9925% | 8.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01894 | -51.9% | 0.9822% | 8.1% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01878 | 51.2% | -0.9627% | -7.9% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.01937 | -37.2% | 0.7208% | 5.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00555 | 120.1% | 0.6665% | 5.5% |  |
| 2018-06-20 | ANIK@2004-01-02 | ANIK | 0.01500 | -37.6% | -0.5643% | -4.7% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.01578 | -35.0% | 0.5524% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.32

- Top 1% of name-days: 55% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -2.66% against -2.54%).
- Against the market: long side -1.27% a year (Sharpe -0.19), short side -1.28% (Sharpe -0.21; positive = its names lagged the market); long share 50%. Raw: long 6.01%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.67% | -0.16 | 0.18 |
| mid | 98% | -2.49% | -0.46 | 0.27 |
| high | -24% | 0.62% | 0.12 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | 0.922% | -36.3% | 34 |
| CCXI@2012-02-08 | CCXI | -0.746% | 29.4% | 21 |
| QURE@2014-02-05 | QURE | -0.455% | 17.9% | 34 |
| ALXN@2004-01-02 | ALXN | -0.402% | 15.8% | 116 |
| RIMM@2004-01-02 | BB | 0.372% | -14.7% | 95 |
| RNT@2004-01-02 | AAN | 0.355% | -14.0% | 113 |
| OAS@2010-06-17 | OAS | -0.333% | 13.1% | 38 |
| MRTX@2013-07-15 | MRTX | 0.317% | -12.5% | 18 |
| ABY@2014-06-13 | ABY | -0.311% | 12.3% | 18 |
| NTCT@2004-01-02 | NTCT | -0.301% | 11.8% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.13410 | -61.9% | -8.3078% | 32.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.07341 | -92.8% | 6.8095% | -26.9% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03677 | 87.0% | 3.1993% | -12.6% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06305 | -50.7% | -3.1975% | 12.6% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | 0.14629 | 21.2% | 3.1043% | -12.2% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.05024 | -55.7% | -2.7986% | 11.0% |  |
| 2016-05-12 | LXU@2004-01-02 | LXU | 0.06158 | 34.3% | 2.1147% | -8.3% |  |
| 2014-03-31 | INSM@2004-01-02 | INSM | 0.18592 | 11.2% | 2.0730% | -8.2% |  |
| 2021-08-05 | PTIE@2004-01-02 | SAVA | 0.12279 | 15.1% | 1.8545% | -7.3% |  |
| 2015-10-30 | RNT@2004-01-02 | AAN | -0.06895 | -26.5% | 1.8249% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **94,215**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
