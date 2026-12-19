# r2_in50_vest_retention__w60

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 60 (variant b), H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.37 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.07 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 312% / 12% / -32% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.62 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.14 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.04 | 0.10 |
| residual Sharpe after momentum and reversal | 0.37 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.11 |
| rank IC x 100 | -0.12 | -0.16 |
| IC t-stat | -1.62 | -2.05 |
| P&L t-stat, gross, unsmoothed | 0.15 | 0.34 |
| Sharpe, gross, best-net half-life | 0.09 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.32 |
| best-net half-life | 10 | 5 |
| style R² | 0.20 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.09 | **0.37** | -0.14 | -0.03 | 0.21 |
| unsmoothed (h0) | 0.04 | 0.32 | -0.14 | -0.03 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.06 | 0.02 | 0.05 | 0.00 | -0.40 | 0.07 | -0.13 | -0.17 | 0.16 | 0.08 | 0.09 | 0.04 | -0.13 | 0.20 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.04 | -0.79% | 0.60% | 4.8% |
| 2 | -0.47 | 0.08 | -0.65% | 0.51% | 4.0% |
| 5 | -0.44 | 0.09 | -0.59% | 0.47% | 3.7% |
| 10 | -0.43 | 0.09 | -0.57% | 0.44% | 3.5% |
| 20 | -0.59 | -0.08 | -0.77% | 0.41% | 3.2% |
| 40 | -0.90 | -0.43 | -1.15% | 0.36% | 2.8% |
| 60 | -0.92 | -0.48 | -1.15% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.11 | -0.10 | -0.11 | -0.09 | -0.11 | -0.11 | -0.11 | -0.10 | -0.09 | -0.10 | -0.10 | -0.09 | -0.08 | -0.11 | -0.09 | -0.09 | -0.07 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.27 | -1.82 | -1.16 | -1.81 | -1.39 | -1.94 |
| 2013 | -0.01 | 0.99 | 0.39 | 0.82 | 0.14 | 1.06 | 0.48 |
| 2014 | -0.08 | 0.82 | 0.22 | 1.10 | 0.37 | 0.94 | 0.40 |
| 2015 | -0.22 | 0.12 | -0.46 | 0.12 | -0.55 | 0.13 | -0.44 |
| 2016 | 0.47 | 1.92 | 1.38 | 1.53 | 0.93 | 1.76 | 1.24 |
| 2017 | -0.28 | -0.37 | -0.94 | -0.55 | -1.21 | -0.33 | -0.87 |
| 2018 | -0.40 | -0.37 | -0.93 | -0.56 | -1.22 | -0.06 | -0.61 |
| 2019 | 0.03 | 0.72 | 0.21 | 0.67 | 0.07 | 0.39 | -0.09 |
| 2020 | -0.15 | -0.21 | -0.66 | -0.18 | -0.67 | -0.08 | -0.54 |
| 2021 | -0.32 | -1.04 | -1.52 | -0.99 | -1.55 | -1.23 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.09

- Top 1% of name-days: 312% of the gross P&L (12% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.09% against 0.13%).
- Against the market: long side 0.60% a year (Sharpe 0.49), short side -0.47% (Sharpe -0.39; positive = its names lagged the market); long share 461%. Raw: long 8.45%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -209% | -0.26% | -0.37 | 0.24 |
| mid | 240% | 0.30% | 0.35 | 0.32 |
| high | 69% | 0.09% | 0.10 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.067% | -53.3% | 377 |
| EHTH@2006-10-13 | EHTH | -0.048% | -38.2% | 1619 |
| AAPL@2004-01-02 | AAPL | -0.046% | -36.4% | 2517 |
| BBG@2004-12-10 | HPR | 0.045% | 36.2% | 1239 |
| WFR@2004-01-02 | SUNE | -0.043% | -34.2% | 462 |
| AMC@2013-12-18 | AMC | 0.041% | 32.7% | 479 |
| NCLH@2013-01-18 | NCLH | 0.040% | 31.9% | 759 |
| AMHC@2004-01-02 | TVTY | -0.039% | -31.3% | 1195 |
| TRUP@2014-07-18 | TRUP | 0.039% | 30.8% | 688 |
| INSP@2004-01-02 | BCOR | 0.038% | 30.1% | 2476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00213 | -89.9% | -0.1911% | -15.2% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00140 | 130.0% | 0.1819% | 14.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00213 | 82.2% | 0.1748% | 13.9% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00262 | 65.0% | 0.1702% | 13.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00223 | -61.9% | -0.1380% | -11.0% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00201 | -66.0% | 0.1325% | 10.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1312% | 10.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00134 | -92.8% | 0.1245% | 9.9% | yes |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00436 | -28.5% | -0.1244% | -9.9% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00253 | 48.9% | 0.1239% | 9.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 523% of the gross P&L (11% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.02% against 0.06%).
- Against the market: long side 0.55% a year (Sharpe 0.45), short side -0.48% (Sharpe -0.38; positive = its names lagged the market); long share 804%. Raw: long 8.40%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -604% | -0.36% | -0.50 | 0.23 |
| mid | 536% | 0.32% | 0.36 | 0.32 |
| high | 168% | 0.10% | 0.12 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.062% | -102.8% | 377 |
| WFR@2004-01-02 | SUNE | -0.053% | -87.9% | 442 |
| EHTH@2006-10-13 | EHTH | -0.051% | -84.8% | 1599 |
| BBG@2004-12-10 | HPR | 0.048% | 79.2% | 1209 |
| IRBT@2005-11-09 | IRBT | 0.046% | 76.1% | 2147 |
| AAPL@2004-01-02 | AAPL | -0.045% | -75.3% | 2517 |
| VMW@2007-08-14 | VMW | 0.045% | 74.9% | 2505 |
| CNMD@2004-01-02 | CNMD | -0.042% | -70.4% | 2352 |
| HLF@2004-12-16 | HLF | 0.041% | 68.1% | 2006 |
| PNFP@2004-01-02 | PNFP | 0.039% | 64.3% | 2177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00208 | -89.9% | -0.1873% | -31.2% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00139 | 130.0% | 0.1812% | 30.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00214 | 82.2% | 0.1762% | 29.3% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00256 | 65.0% | 0.1665% | 27.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00097 | 151.2% | 0.1465% | 24.4% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00203 | -66.0% | 0.1338% | 22.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00212 | -61.9% | -0.1314% | -21.9% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00460 | -28.5% | -0.1313% | -21.9% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | -0.00364 | -34.3% | 0.1247% | 20.8% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00308 | 39.7% | -0.1225% | -20.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.14 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **82,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
