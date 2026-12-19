# r2_in50_vest_retention__cat

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126; the catalogue's vested rule without the 20% withholding check.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.07 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -692% / 11% / 69% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.02 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.15 | -0.09 |
| residual Sharpe after momentum and reversal | 0.21 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.03 |
| rank IC x 100 | -0.08 | -0.12 |
| IC t-stat | -1.17 | -1.55 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.31 |
| Sharpe, gross, best-net half-life | -0.03 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.44 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.03 | **0.21** | -0.13 | -0.02 | 0.20 |
| unsmoothed (h0) | -0.15 | 0.04 | -0.13 | -0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.07 | 0.02 | 0.04 | 0.01 | -0.41 | 0.06 | -0.14 | -0.12 | 0.14 | 0.09 | 0.11 | 0.05 | -0.11 | 0.20 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.15 | -1.06% | 0.60% | 4.8% |
| 2 | -0.67 | -0.10 | -0.90% | 0.51% | 4.0% |
| 5 | -0.59 | -0.05 | -0.79% | 0.47% | 3.7% |
| 10 | -0.58 | -0.07 | -0.78% | 0.44% | 3.5% |
| 20 | -0.54 | -0.03 | -0.69% | 0.41% | 3.2% |
| 40 | -0.66 | -0.18 | -0.83% | 0.36% | 2.8% |
| 60 | -0.76 | -0.31 | -0.95% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.09 | -0.08 | -0.07 | -0.07 | -0.06 | -0.06 | -0.05 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.07 | -0.08 | -0.07 | -0.07 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.54 | -1.06 | -0.05 | -0.73 | -0.54 | -1.06 |
| 2013 | -0.02 | 0.49 | -0.09 | 0.19 | -0.58 | 0.49 | -0.09 |
| 2014 | -0.19 | 1.02 | 0.48 | 0.74 | -0.04 | 1.02 | 0.48 |
| 2015 | 0.06 | 0.18 | -0.38 | 0.49 | -0.21 | 0.18 | -0.38 |
| 2016 | 0.31 | 1.75 | 1.24 | 1.48 | 0.84 | 1.75 | 1.24 |
| 2017 | -0.22 | -1.48 | -2.06 | -1.34 | -2.09 | -1.48 | -2.06 |
| 2018 | -0.23 | -0.02 | -0.54 | -0.36 | -0.99 | -0.02 | -0.54 |
| 2019 | -0.01 | 0.17 | -0.30 | -0.08 | -0.68 | 0.17 | -0.30 |
| 2020 | -0.22 | 0.14 | -0.31 | -0.44 | -0.92 | 0.14 | -0.31 |
| 2021 | -0.22 | -1.93 | -2.40 | -1.82 | -2.41 | -1.93 | -2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.03

- Top 1% of name-days: -692% of the gross P&L (11% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.09% against -0.03%).
- Against the market: long side 0.36% a year (Sharpe 0.30), short side -0.39% (Sharpe -0.34; positive = its names lagged the market); long share -1403%. Raw: long 8.22%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1004% | -0.33% | -0.48 | 0.24 |
| mid | -1333% | 0.44% | 0.46 | 0.32 |
| high | 430% | -0.14% | -0.17 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.052% | 157.7% | 396 |
| WFR@2004-01-02 | SUNE | -0.050% | 149.5% | 522 |
| SOLR@2008-07-24 |  | 0.049% | -146.1% | 506 |
| INFN@2007-06-07 | INFN | -0.048% | 143.1% | 1886 |
| BLDR@2005-06-22 | BLDR | 0.040% | -119.4% | 954 |
| AMC@2013-12-18 | AMC | 0.039% | -117.4% | 584 |
| NVDA@2004-01-02 | NVDA | -0.038% | 113.3% | 2517 |
| PNFP@2004-01-02 | PNFP | 0.037% | -112.6% | 2410 |
| BPFH@2004-01-02 |  | -0.037% | 110.7% | 1690 |
| ITMN@2004-01-02 | ITMN | 0.037% | -110.1% | 467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00230 | 170.8% | 0.3927% | -118.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00229 | -89.9% | -0.2061% | 62.0% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00262 | 65.0% | 0.1701% | -51.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00200 | 82.2% | 0.1643% | -49.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00170 | -92.8% | 0.1574% | -47.3% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00219 | -66.0% | 0.1446% | -43.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00149 | 95.2% | 0.1423% | -42.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00213 | -61.9% | -0.1320% | 39.7% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00305 | 39.7% | -0.1213% | 36.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1135% | -34.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.24% against -0.21%).
- Against the market: long side 0.33% a year (Sharpe 0.27), short side -0.52% (Sharpe -0.41; positive = its names lagged the market); long share -169%. Raw: long 8.18%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 247% | -0.51% | -0.74 | 0.23 |
| mid | -153% | 0.32% | 0.35 | 0.32 |
| high | 7% | -0.01% | -0.02 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INFN@2007-06-07 | INFN | -0.053% | 25.5% | 1872 |
| DNDN@2004-01-02 | DNDN | -0.050% | 23.8% | 206 |
| PNFP@2004-01-02 | PNFP | 0.049% | -23.5% | 2334 |
| UCTT@2004-03-25 | UCTT | -0.048% | 22.9% | 1196 |
| URI@2004-01-02 | URI | 0.046% | -22.2% | 1953 |
| SOLR@2008-07-24 |  | 0.045% | -21.6% | 506 |
| CNMD@2004-01-02 | CNMD | -0.043% | 20.6% | 2355 |
| BLMN@2012-08-08 | BLMN | 0.043% | -20.5% | 1379 |
| TWP@2004-01-02 | TREX | -0.042% | 20.0% | 2501 |
| WFR@2004-01-02 | SUNE | -0.041% | 19.6% | 425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00244 | -89.9% | -0.2196% | 10.5% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00236 | -92.8% | 0.2191% | -10.5% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00273 | -66.0% | 0.1804% | -8.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00218 | 82.2% | 0.1788% | -8.6% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00263 | 65.0% | 0.1709% | -8.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00377 | 39.7% | -0.1499% | 7.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00262 | -55.0% | 0.1442% | -6.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00276 | -51.9% | 0.1431% | -6.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00144 | 95.2% | 0.1371% | -6.6% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | 0.00307 | 40.1% | 0.1233% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.11 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **83,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
