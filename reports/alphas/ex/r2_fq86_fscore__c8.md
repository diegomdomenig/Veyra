# r2_fq86_fscore__c8

Control (one check alone): gross margin above 4 quarters earlier.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 10% / 13% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -0.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.21 |
| residual Sharpe after momentum and reversal | 0.25 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.28 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 2.80 | 3.29 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.68 |
| Sharpe, gross, best-net half-life | 0.38 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.25** | 0.16 | -0.01 | 0.26 |
| unsmoothed (h0) | 0.38 | 0.25 | 0.16 | -0.01 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.04 | 0.04 | -0.00 | -0.06 | 0.48 | 0.03 | 0.30 | 0.09 | -0.21 | -0.18 | -0.13 | -0.12 | 0.22 | 0.28 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.38 | -0.09% | 0.36% | 2.9% |
| 2 | -0.07 | 0.35 | -0.10% | 0.33% | 2.6% |
| 5 | -0.10 | 0.32 | -0.13% | 0.32% | 2.5% |
| 10 | -0.13 | 0.28 | -0.18% | 0.31% | 2.5% |
| 20 | -0.16 | 0.24 | -0.22% | 0.30% | 2.4% |
| 40 | -0.22 | 0.17 | -0.31% | 0.29% | 2.3% |
| 60 | -0.23 | 0.15 | -0.33% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.18 | 0.19 | 0.19 | 0.20 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.27 | -0.78 | -0.27 | -0.78 | -0.27 | -0.78 |
| 2013 | 0.34 | 0.84 | 0.27 | 0.84 | 0.27 | 0.84 | 0.27 |
| 2014 | 0.11 | 1.11 | 0.55 | 1.11 | 0.55 | 1.11 | 0.55 |
| 2015 | 0.10 | -0.32 | -0.80 | -0.32 | -0.80 | -0.32 | -0.80 |
| 2016 | 0.05 | -0.87 | -1.27 | -0.87 | -1.27 | -0.87 | -1.27 |
| 2017 | 0.63 | 1.52 | 1.09 | 1.52 | 1.09 | 1.52 | 1.09 |
| 2018 | 0.12 | -0.32 | -0.76 | -0.32 | -0.76 | -0.32 | -0.76 |
| 2019 | -0.15 | 0.74 | 0.27 | 0.74 | 0.27 | 0.74 | 0.27 |
| 2020 | -0.02 | 0.17 | -0.18 | 0.17 | -0.18 | 0.17 | -0.18 |
| 2021 | 0.85 | 1.63 | 1.17 | 1.63 | 1.17 | 1.63 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -89% of the gross P&L (10% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.62% against 0.52%).
- Against the market: long side 1.34% a year (Sharpe 0.83), short side -0.82% (Sharpe -0.63; positive = its names lagged the market); long share 259%. Raw: long 9.21%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.23% | 0.29 | 0.33 |
| mid | 45% | 0.24% | 0.29 | 0.33 |
| high | 12% | 0.06% | 0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -13.6% | 2145 |
| EXAS@2004-01-02 | EXAS | 0.057% | 11.0% | 1514 |
| STRP@2013-08-01 |  | 0.055% | 10.6% | 565 |
| MELI@2007-08-10 | MELI | -0.046% | -8.7% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.045% | -8.6% | 1133 |
| MW@2004-01-02 | TLRD | 0.043% | 8.2% | 1948 |
| ENPH@2012-03-30 | ENPH | 0.038% | 7.3% | 989 |
| GTT@2013-06-17 | GTT | 0.038% | 7.3% | 819 |
| FLDM@2011-02-10 | FLDM | -0.035% | -6.7% | 701 |
| SYNA@2004-01-02 | SYNA | 0.035% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00133 | 151.2% | 0.2010% | 3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1960% | -3.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00153 | 103.9% | -0.1592% | -3.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00131 | 112.4% | 0.1476% | 2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00126 | 114.4% | 0.1443% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00080 | 170.8% | 0.1361% | 2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00147 | 92.7% | -0.1360% | -2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00146 | -92.8% | 0.1356% | 2.6% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1224% | 2.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00115 | 97.6% | -0.1127% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.31 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **83,393**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
