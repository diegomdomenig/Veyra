# r2_in50_vest_retention__sell

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried), W = 30, H = 126, over the vests of owners who sold at earlier vests only (base < 0.9).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.41** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.22 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.46 / -0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / 54% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -1.03 |
| IC t-stat (Newey-West, 10 lags) | -3.30 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0031 / -3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.53 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.41 | -0.21 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.48 | -0.26 |
| residual Sharpe after momentum and reversal | -0.22 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.46 | -0.26 |
| rank IC x 100 | -0.30 | -0.33 |
| IC t-stat | -3.30 | -3.28 |
| P&L t-stat, gross, unsmoothed | -1.53 | -0.86 |
| Sharpe, gross, best-net half-life | -0.41 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.61 |
| best-net half-life | 5 | 5 |
| style R² | 0.24 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.41 | **-0.22** | -0.19 | -0.02 | 0.26 |
| unsmoothed (h0) | -0.48 | -0.31 | -0.19 | -0.01 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.07 | 0.00 | 0.05 | 0.01 | -0.46 | 0.04 | -0.18 | -0.12 | 0.19 | 0.18 | 0.14 | 0.12 | -0.17 | 0.24 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.48 | -1.75% | 0.67% | 5.3% |
| 2 | -0.94 | -0.46 | -1.61% | 0.57% | 4.5% |
| 5 | -0.86 | -0.41 | -1.47% | 0.52% | 4.2% |
| 10 | -0.93 | -0.49 | -1.55% | 0.49% | 3.9% |
| 20 | -0.92 | -0.49 | -1.48% | 0.45% | 3.6% |
| 40 | -1.14 | -0.72 | -1.74% | 0.39% | 3.1% |
| 60 | -1.07 | -0.69 | -1.63% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.30 | -0.31 | -0.30 | -0.30 | -0.30 | -0.28 | -0.26 | -0.29 | -0.29 | -0.28 | -0.29 | -0.28 | -0.28 | -0.28 | -0.29 | -0.29 | -0.29 | -0.29 | -0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -0.17 | -0.65 | -0.38 | -0.95 | -0.17 | -0.65 |
| 2013 | 0.09 | 0.81 | 0.29 | 0.66 | 0.03 | 0.81 | 0.29 |
| 2014 | -0.36 | 0.07 | -0.49 | 0.10 | -0.56 | 0.07 | -0.49 |
| 2015 | -0.33 | -0.64 | -1.12 | -0.87 | -1.45 | -0.64 | -1.12 |
| 2016 | -0.12 | -0.05 | -0.55 | -0.21 | -0.80 | -0.05 | -0.55 |
| 2017 | -0.50 | -0.77 | -1.31 | -0.75 | -1.39 | -0.77 | -1.31 |
| 2018 | -0.60 | -1.48 | -1.95 | -1.23 | -1.76 | -1.48 | -1.95 |
| 2019 | 0.02 | 0.81 | 0.39 | 0.62 | 0.13 | 0.81 | 0.39 |
| 2020 | -0.59 | -1.02 | -1.34 | -1.20 | -1.58 | -1.02 | -1.34 |
| 2021 | -0.28 | -1.27 | -1.73 | -1.04 | -1.57 | -1.27 | -1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.41

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -0.77% against -0.70%).
- Against the market: long side 0.05% a year (Sharpe 0.04), short side -0.75% (Sharpe -0.46; positive = its names lagged the market); long share -8%. Raw: long 7.91%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | -0.49% | -0.60 | 0.21 |
| mid | -20% | 0.14% | 0.12 | 0.32 |
| high | 50% | -0.35% | -0.30 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.095% | 13.6% | 376 |
| INFN@2007-06-07 | INFN | -0.073% | 10.4% | 1534 |
| SOLR@2008-07-24 |  | 0.065% | -9.4% | 506 |
| WFR@2004-01-02 | SUNE | -0.057% | 8.2% | 140 |
| AAPL@2004-01-02 | AAPL | -0.057% | 8.2% | 2517 |
| BLDR@2005-06-22 | BLDR | 0.055% | -7.9% | 642 |
| CASH@2005-01-12 | CASH | -0.055% | 7.9% | 736 |
| TWP@2004-01-02 | TREX | -0.054% | 7.8% | 2199 |
| OAS@2010-06-17 | OAS | -0.053% | 7.7% | 1163 |
| UCTT@2004-03-25 | UCTT | -0.053% | 7.6% | 1195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00370 | -89.9% | -0.3322% | 4.8% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00395 | 74.6% | 0.2944% | -4.2% |  |
| 2018-12-03 | GBT@2015-08-12 | GBT | 0.00534 | 47.8% | 0.2555% | -3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00266 | -92.8% | 0.2464% | -3.5% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00367 | 65.0% | 0.2386% | -3.4% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00596 | 39.7% | -0.2370% | 3.4% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00345 | -66.0% | 0.2279% | -3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00142 | 151.2% | 0.2147% | -3.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00447 | -44.4% | 0.1981% | -2.8% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | 0.00386 | 51.2% | 0.1976% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.48

- Top 1% of name-days: 28% of the gross P&L (12% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.55 (return a year -0.92% against -0.83%).
- Against the market: long side 0.05% a year (Sharpe 0.04), short side -0.87% (Sharpe -0.52; positive = its names lagged the market); long share -7%. Raw: long 7.91%, short -8.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | -0.61% | -0.74 | 0.21 |
| mid | -3% | 0.02% | 0.02 | 0.32 |
| high | 30% | -0.25% | -0.21 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.078% | 9.4% | 366 |
| INFN@2007-06-07 | INFN | -0.077% | 9.3% | 1494 |
| SOLR@2008-07-24 |  | 0.075% | -9.0% | 506 |
| UCTT@2004-03-25 | UCTT | -0.075% | 9.0% | 1195 |
| TWP@2004-01-02 | TREX | -0.063% | 7.6% | 2184 |
| DNDN@2004-01-02 | DNDN | -0.060% | 7.3% | 206 |
| URI@2004-01-02 | URI | 0.057% | -6.9% | 1946 |
| AAPL@2004-01-02 | AAPL | -0.057% | 6.9% | 2517 |
| CASH@2005-01-12 | CASH | -0.056% | 6.8% | 696 |
| SABR@2014-04-17 | SABR | 0.054% | -6.5% | 618 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00393 | -89.9% | -0.3530% | 4.3% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00336 | -92.8% | 0.3113% | -3.8% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00434 | -66.0% | 0.2863% | -3.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00382 | 74.6% | 0.2849% | -3.4% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00675 | 39.7% | -0.2684% | 3.2% |  |
| 2018-12-03 | GBT@2015-08-12 | GBT | 0.00548 | 47.8% | 0.2622% | -3.2% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00379 | 65.0% | 0.2460% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00153 | 151.2% | 0.2318% | -2.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00440 | -51.9% | 0.2284% | -2.8% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00432 | -52.4% | -0.2262% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.40 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **82,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
