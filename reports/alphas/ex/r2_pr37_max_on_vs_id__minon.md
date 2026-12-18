# r2_pr37_max_on_vs_id__minon

Minus overnight MIN (5 smallest gaps over own std): long the big down gaps.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.26 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.14 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -166% / 12% / 16% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.74 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / -0.52% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | 0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.19 | 0.18 |
| residual Sharpe after momentum and reversal | -0.26 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.25 |
| rank IC x 100 | -0.15 | 0.08 |
| IC t-stat | -1.74 | 0.85 |
| P&L t-stat, gross, unsmoothed | -0.64 | 0.65 |
| Sharpe, gross, best-net half-life | -0.23 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.16 | **-0.26** | -0.15 | 0.14 | 0.18 |
| unsmoothed (h0) | -0.19 | -0.37 | -0.12 | 0.17 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.28 | -0.08 | -0.01 | -0.00 | -0.16 | -0.53 | -0.06 | -0.27 | -0.16 | 0.31 | 0.39 | 0.27 | 0.28 | -0.25 | 0.47 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | -0.19 | -2.86% | 2.24% | 17.8% |
| 2 | -0.95 | -0.16 | -1.91% | 1.34% | 10.7% |
| 5 | -0.85 | -0.21 | -1.75% | 1.07% | 8.5% |
| 10 | -0.80 | -0.26 | -1.69% | 0.89% | 7.0% |
| 20 | -0.72 | -0.28 | -1.59% | 0.72% | 5.7% |
| 40 | -0.62 | -0.27 | -1.46% | 0.58% | 4.6% |
| 60 | -0.54 | -0.23 | -1.34% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.15 | -0.14 | -0.14 | -0.15 | -0.16 | -0.17 | -0.15 | -0.16 | -0.18 | -0.17 | -0.20 | -0.18 | -0.21 | -0.19 | -0.19 | -0.19 | -0.16 | -0.18 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.08 | -0.32 | 0.92 | -1.32 | 0.29 | -0.18 |
| 2013 | -0.23 | -1.63 | -2.92 | -1.90 | -3.92 | -1.37 | -1.79 |
| 2014 | -0.38 | -0.92 | -1.93 | -1.02 | -2.62 | -0.26 | -0.61 |
| 2015 | -0.44 | -0.80 | -1.65 | -0.86 | -2.22 | -1.31 | -1.58 |
| 2016 | 0.18 | 2.17 | 1.17 | 1.73 | 0.10 | 2.04 | 1.75 |
| 2017 | -0.31 | -0.52 | -1.79 | -0.40 | -2.46 | -1.34 | -1.77 |
| 2018 | -0.09 | -0.60 | -1.79 | -0.02 | -1.87 | -0.83 | -1.28 |
| 2019 | 0.19 | 0.83 | -0.22 | 1.37 | -0.33 | 1.03 | 0.67 |
| 2020 | -0.45 | -0.40 | -0.82 | -0.49 | -1.19 | -0.59 | -0.79 |
| 2021 | -0.07 | -0.47 | -1.13 | -0.61 | -1.66 | -0.44 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.16

- Top 1% of name-days: -166% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.27% against -0.31%).
- Against the market: long side 0.09% a year (Sharpe 0.08), short side -0.44% (Sharpe -0.35; positive = its names lagged the market); long share -24%. Raw: long 7.96%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | -0.15% | -0.16 | 0.34 |
| mid | 31% | -0.10% | -0.10 | 0.34 |
| high | 20% | -0.06% | -0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.054% | -17.2% | 2014 |
| YELL@2004-01-02 | YRCW | 0.043% | -13.6% | 1386 |
| ACAD@2004-05-27 | ACAD | -0.040% | 12.8% | 2245 |
| ITCI@2014-01-31 | ITCI | -0.037% | 11.8% | 1595 |
| ANGI@2011-11-17 | ANGI | -0.033% | 10.4% | 2034 |
| GME@2004-01-02 | GME | -0.033% | 10.4% | 2285 |
| SOLR@2008-07-24 |  | -0.031% | 9.9% | 506 |
| MGNX@2013-10-10 | MGNX | -0.031% | 9.8% | 1742 |
| LXU@2004-01-02 | LXU | 0.030% | -9.4% | 1592 |
| ACAT@2004-01-02 |  | 0.028% | -8.9% | 1256 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00126 | 281.1% | 0.3552% | -11.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2158% | 6.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00171 | -92.8% | -0.1587% | 5.1% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1564% | 5.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00180 | 74.6% | 0.1346% | -4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1217% | 3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1190% | 3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00066 | 170.8% | 0.1124% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00101 | 103.9% | 0.1050% | -3.3% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00184 | 55.9% | 0.1030% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: -120% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.34% against -0.37%).
- Against the market: long side 0.09% a year (Sharpe 0.09), short side -0.49% (Sharpe -0.40; positive = its names lagged the market); long share -22%. Raw: long 7.97%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.11% | -0.12 | 0.34 |
| mid | 49% | -0.18% | -0.19 | 0.34 |
| high | 22% | -0.08% | -0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.056% | -15.2% | 2014 |
| GME@2004-01-02 | GME | -0.042% | 11.5% | 2285 |
| ACAD@2004-05-27 | ACAD | -0.037% | 10.2% | 2245 |
| ITCI@2014-01-31 | ITCI | -0.033% | 9.0% | 1595 |
| ANGI@2011-11-17 | ANGI | -0.033% | 8.9% | 2034 |
| YELL@2004-01-02 | YRCW | 0.031% | -8.4% | 1386 |
| ACAT@2004-01-02 |  | 0.029% | -7.8% | 1252 |
| LXU@2004-01-02 | LXU | 0.028% | -7.7% | 1592 |
| TLRY@2018-07-19 | TLRY | -0.026% | 7.1% | 588 |
| PANL@2004-01-02 | OLED | -0.025% | 6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00120 | 281.1% | 0.3373% | -9.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2132% | 5.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00164 | -92.8% | -0.1517% | 4.1% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00088 | 171.6% | -0.1509% | 4.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00179 | 74.6% | 0.1332% | -3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1144% | 3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00074 | 151.2% | -0.1119% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00064 | 170.8% | 0.1095% | -3.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00109 | 99.8% | 0.1088% | -3.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00122 | -87.3% | -0.1067% | 2.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.22 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **18,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
