# r2_in50_vest_retention__ctrl_base

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; firm-trait control: the net-value-weighted mean of base alone (the owners' usual kept) over the main's vests usable in the last 126 sessions; W = 30.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.19 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.37 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 11% / 39% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -1.17 |
| IC t-stat (Newey-West, 10 lags) | -3.79 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -3.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / -0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.16 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | -0.38 | -0.16 |
| residual Sharpe after momentum and reversal | -0.19 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.37 | -0.20 |
| rank IC x 100 | -0.31 | -0.41 |
| IC t-stat | -3.79 | -3.84 |
| P&L t-stat, gross, unsmoothed | -1.24 | -0.52 |
| Sharpe, gross, best-net half-life | -0.34 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.47 |
| best-net half-life | 10 | 10 |
| style R² | 0.40 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.34 | **-0.19** | -0.14 | -0.01 | 0.17 |
| unsmoothed (h0) | -0.38 | -0.21 | -0.15 | -0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.12 | -0.21 | -0.04 | 0.04 | -0.06 | -0.38 | 0.02 | -0.46 | 0.04 | 0.35 | 0.38 | 0.25 | 0.37 | -0.30 | 0.40 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.38 | -1.40% | 0.54% | 4.3% |
| 2 | -0.82 | -0.38 | -1.34% | 0.47% | 3.7% |
| 5 | -0.78 | -0.35 | -1.26% | 0.44% | 3.5% |
| 10 | -0.75 | -0.34 | -1.20% | 0.41% | 3.2% |
| 20 | -0.91 | -0.51 | -1.42% | 0.38% | 3.0% |
| 40 | -0.94 | -0.56 | -1.43% | 0.32% | 2.6% |
| 60 | -0.83 | -0.47 | -1.22% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.31 | -0.32 | -0.32 | -0.32 | -0.31 | -0.33 | -0.32 | -0.31 | -0.31 | -0.30 | -0.29 | -0.29 | -0.30 | -0.28 | -0.29 | -0.28 | -0.28 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.20 | -0.31 | -0.02 | -0.60 | 0.20 | -0.31 |
| 2013 | 0.24 | 1.11 | 0.56 | 1.03 | 0.40 | 1.11 | 0.56 |
| 2014 | -0.52 | -1.21 | -1.81 | -0.73 | -1.42 | -1.21 | -1.81 |
| 2015 | -0.65 | -1.84 | -2.32 | -1.83 | -2.38 | -1.84 | -2.32 |
| 2016 | 0.17 | 1.94 | 1.49 | 1.82 | 1.29 | 1.94 | 1.49 |
| 2017 | -0.43 | -0.20 | -0.72 | -0.69 | -1.28 | -0.20 | -0.72 |
| 2018 | -0.35 | -1.58 | -2.01 | -1.25 | -1.76 | -1.58 | -2.01 |
| 2019 | -0.59 | -0.40 | -0.86 | -0.56 | -1.07 | -0.40 | -0.86 |
| 2020 | -0.84 | -1.67 | -1.97 | -1.69 | -2.04 | -1.67 | -1.97 |
| 2021 | -0.14 | 0.68 | 0.39 | 0.50 | 0.16 | 0.68 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.34

- Top 1% of name-days: -8% of the gross P&L (11% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.59% against -0.54%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.53% (Sharpe -0.46; positive = its names lagged the market); long share 2%. Raw: long 7.86%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | 0.10% | 0.12 | 0.26 |
| mid | 113% | -0.60% | -0.69 | 0.32 |
| high | 5% | -0.03% | -0.03 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMAT@2004-01-02 | AMAT | 0.072% | -13.5% | 2429 |
| REGN@2004-01-02 | REGN | -0.064% | 11.9% | 2517 |
| TWP@2004-01-02 | TREX | -0.060% | 11.1% | 2517 |
| ENTG@2004-01-02 | ENTG | -0.053% | 9.9% | 1563 |
| PNFP@2004-01-02 | PNFP | -0.051% | 9.6% | 2231 |
| KLAC@2004-01-02 | KLAC | -0.051% | 9.5% | 2482 |
| FTNT@2009-11-18 | FTNT | -0.050% | 9.3% | 1909 |
| BAS@2005-12-09 | BAS | 0.049% | -9.2% | 609 |
| RRR@2004-01-02 | CHE | -0.048% | 9.0% | 2517 |
| WFR@2004-01-02 | SUNE | 0.047% | -8.7% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00211 | -89.9% | 0.1899% | -3.5% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00181 | 83.0% | 0.1505% | -2.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00281 | -50.7% | 0.1425% | -2.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00291 | -48.4% | -0.1409% | 2.6% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | -0.00300 | 46.5% | -0.1396% | 2.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00185 | 71.5% | 0.1322% | -2.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00247 | 50.9% | -0.1258% | 2.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00172 | -72.0% | -0.1235% | 2.3% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00249 | -49.7% | 0.1235% | -2.3% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.00235 | -51.5% | -0.1208% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: -2% of the gross P&L (11% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.68% against -0.62%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side -0.59% (Sharpe -0.48; positive = its names lagged the market); long share 6%. Raw: long 7.83%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | 0.22% | 0.27 | 0.25 |
| mid | 120% | -0.74% | -0.81 | 0.32 |
| high | 15% | -0.09% | -0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMAT@2004-01-02 | AMAT | 0.082% | -13.2% | 2389 |
| TWP@2004-01-02 | TREX | -0.078% | 12.6% | 2501 |
| REGN@2004-01-02 | REGN | -0.070% | 11.4% | 2513 |
| SGMS@2004-01-02 | SGMS | 0.062% | -10.0% | 2361 |
| KLAC@2004-01-02 | KLAC | -0.062% | 10.0% | 2459 |
| PNFP@2004-01-02 | PNFP | -0.055% | 8.9% | 2195 |
| ENTG@2004-01-02 | ENTG | -0.055% | 8.9% | 1521 |
| RRR@2004-01-02 | CHE | -0.052% | 8.4% | 2508 |
| BOOT@2014-10-30 | BOOT | -0.051% | 8.3% | 411 |
| FTNT@2009-11-18 | FTNT | -0.051% | 8.3% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00218 | -89.9% | 0.1961% | -3.2% | yes |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00337 | -48.4% | -0.1630% | 2.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00192 | 83.0% | 0.1591% | -2.6% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00313 | -50.7% | 0.1586% | -2.6% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | -0.00334 | 46.5% | -0.1550% | 2.5% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00301 | 50.9% | -0.1532% | 2.5% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00202 | -72.0% | -0.1453% | 2.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00289 | -49.7% | 0.1436% | -2.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00190 | 71.5% | 0.1356% | -2.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00199 | -66.0% | 0.1312% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.44 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **82,322**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
