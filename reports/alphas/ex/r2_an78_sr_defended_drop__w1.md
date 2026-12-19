# r2_an78_sr_defended_drop__w1

As main with the response window d .. d+1, DECAY from d+2.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.03 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.01 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 25% / 245% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.47 | -0.13 |
| residual Sharpe after momentum and reversal | -0.03 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.05 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.38 | 0.63 |
| P&L t-stat, gross, unsmoothed | -1.43 | -0.41 |
| Sharpe, gross, best-net half-life | 0.11 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.03** | 0.25 | -0.02 | 0.19 |
| unsmoothed (h0) | -0.47 | -0.49 | 0.20 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.21 | -0.02 | 0.03 | 0.03 | 0.42 | 0.03 | 0.20 | 0.03 | -0.21 | -0.21 | -0.25 | -0.23 | 0.16 | 0.23 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.47 | -7.83% | 4.11% | 32.6% |
| 2 | -0.66 | -0.27 | -4.43% | 2.39% | 18.9% |
| 5 | -0.56 | -0.24 | -3.26% | 1.62% | 12.9% |
| 10 | -0.54 | -0.24 | -2.44% | 1.12% | 8.9% |
| 20 | -0.44 | -0.15 | -1.53% | 0.75% | 6.0% |
| 40 | -0.27 | 0.00 | -0.77% | 0.53% | 4.2% |
| 60 | -0.16 | 0.11 | -0.42% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | -0.03 | -0.03 | -0.02 | 0.02 | -0.01 | -0.01 | -0.01 | -0.00 | -0.03 | -0.00 | 0.01 | -0.03 | -0.03 | -0.05 | -0.07 | -0.07 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -1.91 | -2.21 | 0.19 | -0.52 | -1.91 | -2.21 |
| 2013 | 0.11 | 0.59 | 0.22 | 0.58 | -0.29 | 0.59 | 0.22 |
| 2014 | 0.15 | 2.38 | 2.11 | 1.31 | 0.88 | 2.38 | 2.11 |
| 2015 | 0.05 | -0.39 | -0.66 | -1.66 | -2.25 | -0.39 | -0.66 |
| 2016 | -0.36 | -0.58 | -0.86 | -1.80 | -2.48 | -0.58 | -0.86 |
| 2017 | -0.18 | 0.70 | 0.44 | -1.67 | -2.30 | 0.70 | 0.44 |
| 2018 | -0.08 | 0.52 | 0.25 | -1.24 | -1.98 | 0.52 | 0.25 |
| 2019 | 0.22 | -0.21 | -0.45 | 0.97 | 0.24 | -0.21 | -0.45 |
| 2020 | -0.02 | -0.14 | -0.37 | -1.00 | -1.49 | -0.14 | -0.37 |
| 2021 | 0.08 | 0.11 | -0.13 | -0.59 | -1.07 | 0.11 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: 78% of the gross P&L (25% of the absolute contributions); top 10 names: 245%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.27%).
- Against the market: long side 0.45% a year (Sharpe 0.20), short side -0.18% (Sharpe -0.09; positive = its names lagged the market); long share 168%. Raw: long 8.32%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.31% | 0.25 | 0.22 |
| mid | 26% | 0.07% | 0.05 | 0.33 |
| high | -37% | -0.10% | -0.05 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.235% | 85.5% | 271 |
| TSLA@2010-06-29 | TSLA | 0.117% | 42.6% | 2506 |
| ENDP@2004-01-02 | ENDP | -0.096% | -34.9% | 1865 |
| ETSY@2015-04-16 | ETSY | 0.094% | 34.3% | 1297 |
| IMMU@2004-01-02 |  | 0.090% | 32.9% | 468 |
| AKAO@2014-03-12 | AKAO | -0.088% | -32.1% | 102 |
| VNCE@2013-11-22 | VNCE | 0.083% | 30.1% | 134 |
| FSLR@2006-11-17 | FSLR | 0.080% | 29.2% | 2517 |
| PENN@2004-01-02 | PENN | 0.079% | 28.9% | 2125 |
| RLYP@2013-11-15 |  | 0.079% | 28.8% | 236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01394 | -92.8% | 1.2928% | 47.1% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00397 | 193.5% | 0.7675% | 28.0% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01512 | 49.0% | 0.7402% | 27.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01306 | -55.0% | 0.7183% | 26.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01387 | 51.2% | -0.7107% | -25.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01316 | -51.9% | 0.6826% | 24.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00865 | 67.6% | 0.5851% | 21.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00501 | 114.4% | -0.5730% | -20.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01079 | 52.5% | 0.5664% | 20.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00586 | -87.3% | -0.5122% | -18.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.47

- Top 1% of name-days: 70% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -3.67% against -3.47%).
- Against the market: long side -2.35% a year (Sharpe -0.41), short side -1.09% (Sharpe -0.17; positive = its names lagged the market); long share 68%. Raw: long 4.73%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.15% | 0.04 | 0.21 |
| mid | 94% | -3.28% | -0.70 | 0.32 |
| high | 10% | -0.35% | -0.07 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | 0.965% | -27.8% | 45 |
| EB@2018-09-20 | EB | 0.503% | -14.5% | 40 |
| FXCM@2010-12-02 | FXCM | -0.449% | 12.9% | 24 |
| CCXI@2012-02-08 | CCXI | -0.408% | 11.7% | 24 |
| VRX@2004-01-02 | BHC | -0.366% | 10.5% | 182 |
| FSLR@2006-11-17 | FSLR | 0.359% | -10.3% | 302 |
| LBIO@2015-02-26 | IOVA | -0.326% | 9.4% | 63 |
| INSM@2004-01-02 | INSM | -0.278% | 8.0% | 80 |
| MW@2004-01-02 | TLRD | -0.265% | 7.6% | 98 |
| IMMU@2004-01-02 | IMMU | 0.258% | -7.4% | 61 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.08068 | -92.8% | 7.4841% | -21.6% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.07263 | -61.9% | -4.4993% | 13.0% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.09173 | 45.6% | -4.1850% | 12.1% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.12488 | -21.0% | -2.6176% | 7.5% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | 0.13858 | 17.9% | 2.4815% | -7.2% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.25667 | 9.5% | 2.4506% | -7.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02739 | 87.0% | 2.3832% | -6.9% |  |
| 2021-07-20 | GKOS@2015-06-25 | GKOS | -0.15439 | -14.9% | 2.2976% | -6.6% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.05658 | 40.4% | 2.2865% | -6.6% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.03733 | -50.7% | -1.8930% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.06 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **93,893**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
