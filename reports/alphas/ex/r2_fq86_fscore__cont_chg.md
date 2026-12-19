# r2_fq86_fscore__cont_chg

Continuous change part: mean rank of the changes in ROA, leverage (negative), current ratio, gross margin and asset turnover against 4 quarters earlier (quantities of checks 3, 5, 6, 8, 9; overlaps FU-C).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.35 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 659% / 12% / -71% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.27 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | -0.27 |
| residual Sharpe after momentum and reversal | -0.35 | -0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.22 |
| rank IC x 100 | 0.33 | 0.35 |
| IC t-stat | 3.97 | 3.73 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.84 |
| Sharpe, gross, best-net half-life | -0.08 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.08 | **-0.35** | 0.19 | 0.01 | 0.28 |
| unsmoothed (h0) | -0.15 | -0.55 | 0.24 | 0.02 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.10 | 0.01 | -0.01 | 0.03 | 0.49 | -0.03 | 0.39 | 0.06 | -0.20 | -0.25 | -0.04 | -0.21 | 0.36 | 0.38 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.15 | -0.97% | 0.45% | 3.6% |
| 2 | -0.56 | -0.19 | -0.95% | 0.38% | 3.0% |
| 5 | -0.57 | -0.20 | -0.96% | 0.36% | 2.9% |
| 10 | -0.58 | -0.22 | -0.97% | 0.34% | 2.7% |
| 20 | -0.58 | -0.23 | -0.96% | 0.32% | 2.6% |
| 40 | -0.49 | -0.15 | -0.79% | 0.30% | 2.4% |
| 60 | -0.41 | -0.08 | -0.68% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.32 | 0.30 | 0.29 | 0.29 | 0.28 | 0.27 | 0.27 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | -0.52 | -0.94 | -0.33 | -0.91 | -0.52 | -0.94 |
| 2013 | 0.23 | 0.05 | -0.42 | -0.52 | -1.13 | 0.05 | -0.42 |
| 2014 | 0.73 | 1.95 | 1.49 | 2.03 | 1.42 | 1.95 | 1.49 |
| 2015 | 0.76 | 0.86 | 0.58 | 0.98 | 0.64 | 0.86 | 0.58 |
| 2016 | -0.04 | -2.26 | -2.54 | -2.16 | -2.53 | -2.26 | -2.54 |
| 2017 | 0.73 | -0.33 | -0.66 | 0.55 | 0.13 | -0.33 | -0.66 |
| 2018 | 0.14 | -0.11 | -0.44 | -0.60 | -1.05 | -0.11 | -0.44 |
| 2019 | -0.30 | -0.87 | -1.21 | -1.81 | -2.27 | -0.87 | -1.21 |
| 2020 | 0.06 | 0.15 | -0.17 | -0.30 | -0.61 | 0.15 | -0.17 |
| 2021 | 0.47 | 0.81 | 0.53 | 0.90 | 0.52 | 0.81 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.08

- Top 1% of name-days: 659% of the gross P&L (12% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against -0.13%).
- Against the market: long side 0.12% a year (Sharpe 0.08), short side -0.26% (Sharpe -0.20; positive = its names lagged the market); long share -86%. Raw: long 7.99%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 243% | -0.32% | -0.37 | 0.32 |
| mid | -221% | 0.29% | 0.32 | 0.33 |
| high | 78% | -0.10% | -0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.061% | -45.8% | 2331 |
| AMC@2013-12-18 | AMC | -0.054% | 40.3% | 1255 |
| EXAS@2004-01-02 | EXAS | 0.053% | -39.5% | 2469 |
| ALNY@2004-05-28 | ALNY | -0.050% | 37.8% | 2487 |
| AMD@2004-01-02 | AMD | 0.049% | -36.8% | 1532 |
| MU@2004-01-02 | MU | -0.043% | 32.2% | 2517 |
| X@2004-01-02 | X | -0.042% | 31.7% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.041% | -30.7% | 442 |
| ENPH@2012-03-30 | ENPH | 0.041% | -30.5% | 989 |
| GME@2004-01-02 | GME | 0.040% | -30.0% | 2265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00158 | 171.6% | -0.2718% | 20.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00127 | 193.5% | -0.2451% | 18.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1969% | -14.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00112 | 172.2% | -0.1930% | 14.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00192 | 95.2% | -0.1831% | 13.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00142 | 121.7% | -0.1725% | 13.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00165 | 103.9% | 0.1709% | -12.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00144 | 112.2% | -0.1618% | 12.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00155 | 97.6% | -0.1511% | 11.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00160 | -92.8% | 0.1484% | -11.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 486% of the gross P&L (12% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.16% against -0.26%).
- Against the market: long side 0.11% a year (Sharpe 0.07), short side -0.38% (Sharpe -0.29; positive = its names lagged the market); long share -41%. Raw: long 7.98%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | -0.30% | -0.34 | 0.31 |
| mid | -87% | 0.23% | 0.24 | 0.33 |
| high | 72% | -0.19% | -0.23 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.071% | -26.9% | 2349 |
| AMD@2004-01-02 | AMD | 0.050% | -19.0% | 1532 |
| SPWRA@2008-09-30 | SPWR | 0.048% | -18.2% | 2331 |
| X@2004-01-02 | X | -0.045% | 17.1% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.042% | -16.2% | 2420 |
| LE@2014-04-07 | LE | 0.041% | -15.7% | 1561 |
| ALNY@2004-05-28 | ALNY | -0.039% | 15.0% | 2420 |
| LSCC@2004-01-02 | LSCC | 0.038% | -14.5% | 1828 |
| WTW@2004-01-02 | WW | 0.037% | -14.2% | 2411 |
| AMC@2013-12-18 | AMC | -0.036% | 13.9% | 1255 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00094 | 295.4% | 0.2763% | -10.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 230.9% | 0.2542% | -9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2110% | 8.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00221 | -92.8% | 0.2049% | -7.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00121 | 168.1% | 0.2029% | -7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1638% | 6.3% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00335 | -48.6% | -0.1627% | 6.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00094 | 172.2% | -0.1621% | 6.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1549% | 5.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00121 | 119.6% | -0.1449% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.53 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **84,079**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
