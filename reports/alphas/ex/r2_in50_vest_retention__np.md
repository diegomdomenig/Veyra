# r2_in50_vest_retention__np

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, without a 10b5-1 flag (variant d), with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.14 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / -52% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 30% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.15 |
| best-gross half-life | 2 | 20 |
| Sharpe, gross, unsmoothed | 0.07 | 0.08 |
| residual Sharpe after momentum and reversal | 0.33 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.16 |
| rank IC x 100 | -0.01 | -0.03 |
| IC t-stat | -0.21 | -0.38 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.28 |
| Sharpe, gross, best-net half-life | 0.13 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.35 |
| best-net half-life | 20 | 20 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.14 | **0.33** | -0.09 | -0.02 | 0.12 |
| unsmoothed (h0) | 0.07 | 0.24 | -0.09 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | -0.03 | 0.01 | 0.03 | 0.04 | -0.31 | 0.11 | -0.10 | -0.12 | 0.10 | 0.05 | 0.08 | 0.01 | -0.11 | 0.14 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.07 | -0.75% | 0.58% | 4.6% |
| 2 | -0.48 | 0.14 | -0.58% | 0.50% | 4.0% |
| 5 | -0.49 | 0.09 | -0.60% | 0.46% | 3.7% |
| 10 | -0.44 | 0.12 | -0.54% | 0.43% | 3.4% |
| 20 | -0.42 | 0.13 | -0.50% | 0.40% | 3.2% |
| 40 | -0.66 | -0.14 | -0.76% | 0.35% | 2.8% |
| 60 | -0.77 | -0.28 | -0.86% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.01 | 0.00 | 0.00 | 0.00 | 0.01 | 0.01 | -0.01 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.04 | -0.03 | -0.03 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.38 | -0.24 | 0.32 | -0.38 | -0.44 | -1.00 |
| 2013 | -0.18 | -1.14 | -1.80 | -1.44 | -2.18 | -1.01 | -1.59 |
| 2014 | 0.02 | 1.68 | 0.94 | 1.55 | 0.70 | 1.34 | 0.72 |
| 2015 | 0.40 | 1.28 | 0.61 | 1.22 | 0.49 | 1.13 | 0.53 |
| 2016 | 0.30 | 1.40 | 0.80 | 1.23 | 0.57 | 1.57 | 1.01 |
| 2017 | -0.21 | -1.83 | -2.63 | -1.55 | -2.43 | -1.41 | -2.09 |
| 2018 | -0.24 | 0.24 | -0.44 | 0.24 | -0.48 | 0.77 | 0.13 |
| 2019 | -0.14 | -0.11 | -0.75 | -0.34 | -1.06 | -0.18 | -0.77 |
| 2020 | -0.10 | -0.11 | -0.57 | -0.11 | -0.61 | 0.12 | -0.31 |
| 2021 | 0.13 | -0.53 | -1.09 | -0.49 | -1.11 | -0.58 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.14

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.17% against 0.16%).
- Against the market: long side 0.39% a year (Sharpe 0.29), short side -0.23% (Sharpe -0.17; positive = its names lagged the market); long share 236%. Raw: long 8.26%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | -0.12% | -0.18 | 0.23 |
| mid | 167% | 0.28% | 0.33 | 0.31 |
| high | 6% | 0.01% | 0.01 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.059% | -35.7% | 437 |
| PNFP@2004-01-02 | PNFP | 0.046% | 27.6% | 2207 |
| BLDR@2005-06-22 | BLDR | 0.045% | 27.2% | 774 |
| BLMN@2012-08-08 | BLMN | 0.043% | 25.9% | 1387 |
| AMD@2004-01-02 | AMD | -0.041% | -24.8% | 701 |
| DAR@2004-01-02 | DAR | -0.041% | -24.7% | 1964 |
| ANGI@2011-11-17 | ANGI | -0.040% | -24.4% | 1121 |
| HCA@2011-03-10 | HCA | -0.039% | -23.9% | 1963 |
| URI@2004-01-02 | URI | 0.039% | 23.7% | 1993 |
| ANF@2004-01-02 | ANF | -0.037% | -22.2% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00250 | -89.9% | -0.2246% | -13.6% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00141 | -92.8% | 0.1305% | 7.9% | yes |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00453 | -28.5% | -0.1294% | -7.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00173 | 66.2% | -0.1143% | -6.9% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00196 | 58.0% | 0.1140% | 6.9% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | 0.00248 | -45.4% | -0.1128% | -6.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00216 | -50.7% | 0.1096% | 6.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00118 | 92.6% | -0.1093% | -6.6% |  |
| 2021-02-05 | TDCw@2007-09-12 | TDC | -0.00288 | 37.1% | -0.1066% | -6.5% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | 0.00206 | 51.2% | 0.1057% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -17% of the gross P&L (11% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.10% against 0.09%).
- Against the market: long side 0.32% a year (Sharpe 0.24), short side -0.23% (Sharpe -0.17; positive = its names lagged the market); long share 357%. Raw: long 8.18%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -280% | -0.25% | -0.36 | 0.23 |
| mid | 275% | 0.24% | 0.29 | 0.31 |
| high | 106% | 0.09% | 0.11 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PNFP@2004-01-02 | PNFP | 0.049% | 55.7% | 2195 |
| URI@2004-01-02 | URI | 0.047% | 53.2% | 1953 |
| BLDR@2005-06-22 | BLDR | 0.046% | 52.0% | 754 |
| WFR@2004-01-02 | SUNE | -0.045% | -51.4% | 425 |
| BLMN@2012-08-08 | BLMN | 0.043% | 48.7% | 1379 |
| AMD@2004-01-02 | AMD | -0.042% | -48.2% | 689 |
| HCA@2011-03-10 | HCA | -0.039% | -44.0% | 1947 |
| PLXS@2004-01-02 | PLXS | 0.038% | 43.6% | 1080 |
| DAR@2004-01-02 | DAR | -0.038% | -42.7% | 1940 |
| CENTA@2007-02-06 | CENTA | -0.037% | -41.7% | 1533 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00249 | -89.9% | -0.2239% | -25.5% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00146 | -92.8% | 0.1356% | 15.4% | yes |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00448 | -28.5% | -0.1279% | -14.5% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00199 | 58.0% | 0.1155% | 13.1% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | 0.00249 | -45.4% | -0.1129% | -12.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00220 | -50.7% | 0.1117% | 12.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00118 | 92.6% | -0.1093% | -12.4% |  |
| 2021-02-05 | TDCw@2007-09-12 | TDC | -0.00287 | 37.1% | -0.1064% | -12.1% |  |
| 2012-08-07 | BSFT@2010-06-16 | BSFT | -0.00310 | 34.2% | -0.1061% | -12.1% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | 0.00207 | 51.2% | 0.1060% | 12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.03 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **82,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
