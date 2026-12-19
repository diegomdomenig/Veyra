# r2_an78_sr_defended_drop__w1s

As main with the response window d .. d+1 and the start at d+1: DECAY(def, d+1, 21) (items known by 15:30 of d+1).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 25% / 320% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.57 | -0.21 |
| residual Sharpe after momentum and reversal | -0.06 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.06 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.31 | 0.86 |
| P&L t-stat, gross, unsmoothed | -1.83 | -0.64 |
| Sharpe, gross, best-net half-life | 0.08 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **-0.06** | 0.25 | -0.03 | 0.19 |
| unsmoothed (h0) | -0.57 | -0.58 | 0.23 | -0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.21 | -0.02 | 0.03 | 0.03 | 0.42 | 0.03 | 0.19 | 0.03 | -0.21 | -0.21 | -0.25 | -0.23 | 0.16 | 0.23 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.57 | -8.76% | 4.12% | 32.7% |
| 2 | -0.75 | -0.35 | -4.97% | 2.39% | 19.0% |
| 5 | -0.66 | -0.33 | -3.71% | 1.62% | 12.9% |
| 10 | -0.60 | -0.29 | -2.66% | 1.12% | 8.9% |
| 20 | -0.48 | -0.20 | -1.69% | 0.75% | 5.9% |
| 40 | -0.30 | -0.03 | -0.86% | 0.53% | 4.2% |
| 60 | -0.19 | 0.08 | -0.49% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.00 | -0.04 | -0.04 | -0.00 | 0.03 | -0.00 | -0.01 | -0.01 | 0.00 | -0.03 | 0.00 | 0.01 | -0.03 | -0.03 | -0.06 | -0.06 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -1.94 | -2.25 | 0.48 | -0.22 | -1.94 | -2.25 |
| 2013 | 0.02 | 0.53 | 0.16 | -0.01 | -0.85 | 0.53 | 0.16 |
| 2014 | 0.14 | 2.38 | 2.12 | 1.28 | 0.69 | 2.38 | 2.12 |
| 2015 | -0.05 | -0.46 | -0.73 | -0.85 | -1.28 | -0.46 | -0.73 |
| 2016 | -0.25 | -0.55 | -0.83 | -0.95 | -1.56 | -0.55 | -0.83 |
| 2017 | -0.32 | 0.59 | 0.32 | -2.54 | -3.14 | 0.59 | 0.32 |
| 2018 | -0.03 | 0.46 | 0.18 | -1.78 | -2.51 | 0.46 | 0.18 |
| 2019 | 0.33 | -0.17 | -0.41 | 0.99 | 0.31 | -0.17 | -0.41 |
| 2020 | -0.04 | -0.12 | -0.35 | -0.91 | -1.41 | -0.12 | -0.35 |
| 2021 | 0.11 | 0.07 | -0.17 | -0.98 | -1.41 | 0.07 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: 90% of the gross P&L (25% of the absolute contributions); top 10 names: 320%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against 0.21%).
- Against the market: long side 0.39% a year (Sharpe 0.18), short side -0.19% (Sharpe -0.09; positive = its names lagged the market); long share 191%. Raw: long 8.26%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 0.30% | 0.24 | 0.22 |
| mid | 11% | 0.02% | 0.01 | 0.33 |
| high | -54% | -0.11% | -0.06 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.230% | 108.6% | 272 |
| TSLA@2010-06-29 | TSLA | 0.119% | 56.2% | 2507 |
| ENDP@2004-01-02 | ENDP | -0.097% | -45.6% | 1865 |
| IMMU@2004-01-02 |  | 0.095% | 44.8% | 469 |
| ETSY@2015-04-16 | ETSY | 0.094% | 44.6% | 1298 |
| AKAO@2014-03-12 | AKAO | -0.088% | -41.5% | 103 |
| FSLR@2006-11-17 | FSLR | 0.083% | 39.2% | 2517 |
| PENN@2004-01-02 | PENN | 0.082% | 38.6% | 2126 |
| VNCE@2013-11-22 | VNCE | 0.080% | 37.9% | 135 |
| RLYP@2013-11-15 |  | 0.079% | 37.5% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01378 | -92.8% | 1.2786% | 60.5% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00396 | 193.5% | 0.7664% | 36.2% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01458 | 49.0% | 0.7140% | 33.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01368 | 51.2% | -0.7012% | -33.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01263 | -55.0% | 0.6944% | 32.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01265 | -51.9% | 0.6560% | 31.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00864 | 67.6% | 0.5843% | 27.6% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01068 | 52.5% | 0.5610% | 26.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00489 | 114.4% | -0.5595% | -26.5% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.01288 | -37.2% | 0.4794% | 22.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 60% of the gross P&L (16% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -4.71% against -4.39%).
- Against the market: long side -3.91% a year (Sharpe -0.64), short side -0.43% (Sharpe -0.07; positive = its names lagged the market); long share 90%. Raw: long 3.55%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.11% | 0.02 | 0.21 |
| mid | 74% | -3.25% | -0.68 | 0.33 |
| high | 29% | -1.25% | -0.27 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EB@2018-09-20 | EB | 0.452% | -10.3% | 40 |
| CCXI@2012-02-08 | CCXI | -0.414% | 9.4% | 24 |
| HZNP@2011-07-28 | HZNP | -0.413% | 9.4% | 84 |
| FXCM@2010-12-02 | FXCM | 0.388% | -8.8% | 24 |
| LBIO@2015-02-26 | IOVA | -0.373% | 8.5% | 63 |
| SFIX@2017-11-17 | SFIX | 0.370% | -8.4% | 105 |
| SAGE@2014-07-18 | SAGE | -0.352% | 8.0% | 85 |
| SOLR@2008-07-24 | GTAT | 0.350% | -8.0% | 46 |
| MDV@2006-03-15 | MDVN | 0.348% | -7.9% | 84 |
| THLD@2005-02-04 | MTEM | -0.304% | 6.9% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.09352 | -87.3% | 8.1671% | -18.6% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.07066 | -61.9% | -4.3774% | 10.0% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.14953 | -21.0% | -3.1344% | 7.1% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.06779 | 45.6% | -3.0928% | 7.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.06737 | 40.4% | 2.7226% | -6.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02882 | 87.0% | 2.5074% | -5.7% |  |
| 2021-07-20 | GKOS@2015-06-25 | GKOS | -0.16752 | -14.9% | 2.4929% | -5.7% |  |
| 2021-04-16 | THLD@2005-02-04 | MTEM | 0.33503 | -6.8% | -2.2694% | 5.2% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.23713 | 9.5% | 2.2640% | -5.2% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.04981 | -40.7% | 2.0255% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **94,173**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
