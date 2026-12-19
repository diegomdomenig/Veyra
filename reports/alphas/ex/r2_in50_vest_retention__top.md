# r2_in50_vest_retention__top

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried), vests of CEO, CFO, COO, president or chair only (variant c); W = 30, H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.37 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.11 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 12% / 83% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 29% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.13 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.04 | 0.02 |
| residual Sharpe after momentum and reversal | 0.37 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.07 |
| rank IC x 100 | -0.07 | -0.12 |
| IC t-stat | -1.04 | -1.59 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.05 |
| Sharpe, gross, best-net half-life | 0.17 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.34 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.17 | **0.37** | -0.10 | -0.02 | 0.12 |
| unsmoothed (h0) | 0.04 | 0.18 | -0.11 | -0.00 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.07 | 0.03 | 0.02 | -0.00 | -0.31 | 0.07 | -0.09 | -0.08 | 0.13 | 0.06 | 0.11 | 0.04 | -0.08 | 0.12 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.04 | -0.81% | 0.61% | 4.8% |
| 2 | -0.48 | 0.06 | -0.69% | 0.53% | 4.2% |
| 5 | -0.39 | 0.14 | -0.55% | 0.49% | 3.9% |
| 10 | -0.40 | 0.11 | -0.56% | 0.46% | 3.7% |
| 20 | -0.34 | 0.17 | -0.46% | 0.43% | 3.4% |
| 40 | -0.68 | -0.19 | -0.86% | 0.37% | 3.0% |
| 60 | -0.67 | -0.22 | -0.84% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.08 | -0.07 | -0.07 | -0.06 | -0.06 | -0.04 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -1.33 | -1.89 | -0.63 | -1.26 | -1.33 | -1.89 |
| 2013 | 0.12 | 2.12 | 1.56 | 1.81 | 1.10 | 2.12 | 1.56 |
| 2014 | -0.14 | 1.24 | 0.72 | 1.33 | 0.65 | 1.24 | 0.72 |
| 2015 | 0.13 | 1.02 | 0.47 | 0.85 | 0.20 | 1.02 | 0.47 |
| 2016 | 0.24 | 1.79 | 1.27 | 1.27 | 0.68 | 1.79 | 1.27 |
| 2017 | 0.01 | -0.09 | -0.72 | -0.31 | -1.02 | -0.09 | -0.72 |
| 2018 | -0.42 | -0.69 | -1.20 | -0.95 | -1.50 | -0.69 | -1.20 |
| 2019 | 0.07 | 0.46 | -0.05 | 0.31 | -0.30 | 0.46 | -0.05 |
| 2020 | -0.31 | -0.38 | -0.82 | -0.63 | -1.09 | -0.38 | -0.82 |
| 2021 | -0.20 | -1.76 | -2.21 | -1.79 | -2.36 | -1.76 | -2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.17

- Top 1% of name-days: 119% of the gross P&L (12% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.14% against 0.23%).
- Against the market: long side 0.49% a year (Sharpe 0.39), short side -0.27% (Sharpe -0.22; positive = its names lagged the market); long share 217%. Raw: long 8.35%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -87% | -0.20% | -0.27 | 0.24 |
| mid | 301% | 0.68% | 0.69 | 0.32 |
| high | -114% | -0.26% | -0.28 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 | ITMN | 0.065% | 28.8% | 467 |
| INSP@2004-01-02 | BCOR | 0.063% | 27.8% | 2342 |
| TLRY@2018-07-19 | TLRY | -0.062% | -27.5% | 396 |
| SOLR@2008-07-24 |  | 0.056% | 24.9% | 506 |
| INFN@2007-06-07 | INFN | -0.055% | -24.5% | 1865 |
| WFR@2004-01-02 | SUNE | -0.053% | -23.3% | 522 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 19.8% | 1987 |
| BBG@2004-12-10 | HPR | 0.044% | 19.3% | 1267 |
| BLDR@2005-06-22 | BLDR | 0.043% | 19.0% | 933 |
| FTNT@2009-11-18 | FTNT | 0.043% | 18.9% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00339 | 170.8% | 0.5789% | 25.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00311 | -89.9% | -0.2797% | -12.4% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00230 | -92.8% | 0.2135% | 9.5% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00213 | 82.2% | 0.1754% | 7.8% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00387 | 39.7% | -0.1537% | -6.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00232 | -66.0% | 0.1532% | 6.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00231 | -61.9% | -0.1432% | -6.3% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00478 | -28.5% | -0.1364% | -6.0% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | -0.00389 | -34.3% | 0.1333% | 5.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00237 | -55.0% | 0.1304% | 5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: -588%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.05%).
- Against the market: long side 0.46% a year (Sharpe 0.35), short side -0.40% (Sharpe -0.30; positive = its names lagged the market); long share 805%. Raw: long 8.32%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -716% | -0.37% | -0.48 | 0.23 |
| mid | 1140% | 0.58% | 0.58 | 0.32 |
| high | -324% | -0.17% | -0.16 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.076% | 148.5% | 503 |
| INFN@2007-06-07 | INFN | -0.072% | -141.1% | 1850 |
| DNDN@2004-01-02 | DNDN | -0.064% | -125.5% | 183 |
| PNFP@2004-01-02 | PNFP | 0.060% | 117.9% | 2195 |
| UCTT@2004-03-25 | UCTT | -0.054% | -104.7% | 1006 |
| TWP@2004-01-02 | TREX | -0.053% | -104.4% | 2263 |
| ANF@2004-01-02 | ANF | -0.051% | -99.8% | 1970 |
| WFR@2004-01-02 | SUNE | -0.050% | -97.1% | 425 |
| OAS@2010-06-17 | OAS | -0.047% | -91.5% | 1498 |
| TLRY@2018-07-19 | TLRY | -0.046% | -90.3% | 396 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00351 | -92.8% | 0.3258% | 63.8% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00358 | -89.9% | -0.3218% | -63.1% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00442 | -51.9% | 0.2294% | 44.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00398 | -55.0% | 0.2188% | 42.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00320 | -66.0% | 0.2113% | 41.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00237 | 82.2% | 0.1951% | 38.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00470 | 39.7% | -0.1866% | -36.6% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00355 | 51.2% | -0.1821% | -35.7% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00562 | -28.5% | -0.1603% | -31.4% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.00412 | -37.2% | 0.1534% | 30.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.05 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **82,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
