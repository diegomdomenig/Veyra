# r2_ma26_aday_beta_spread__raw

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the raw spread, not shrunk.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.54 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 13% / -15% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.38 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.22 |
| residual Sharpe after momentum and reversal | 0.54 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.38 |
| rank IC x 100 | 0.36 | 0.21 |
| IC t-stat | 1.70 | 0.78 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.72 |
| Sharpe, gross, best-net half-life | 0.39 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.00 |
| best-net half-life | 40 | 10 |
| style R² | 0.09 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.45 | **0.54** | -0.05 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.42 | 0.45 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.09 | -0.01 | 0.06 | -0.22 | 0.07 | 0.11 | 0.04 | 0.07 | -0.06 | -0.05 | -0.06 | -0.03 | -0.10 | 0.09 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.99 | 0.42 | -2.75% | 2.98% | 23.6% |
| 2 | -1.31 | 0.45 | -1.74% | 2.19% | 17.4% |
| 5 | -0.50 | 0.28 | -0.81% | 1.03% | 8.2% |
| 10 | 0.04 | 0.38 | 0.06% | 0.29% | 2.3% |
| 20 | 0.04 | 0.39 | 0.06% | 0.28% | 2.2% |
| 40 | 0.04 | 0.39 | 0.06% | 0.27% | 2.2% |
| 60 | 0.03 | 0.38 | 0.05% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.58 | 0.06 | 0.17 | 0.32 | 0.52 | 0.05 | 0.32 | 0.19 | 0.11 | -0.03 | 0.27 | 0.86 | 0.37 | 0.33 | 0.25 | 0.47 | 0.26 | -0.21 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.31 | -2.04 | 0.57 | -5.55 | 0.91 | 0.53 |
| 2013 | 0.28 | 0.25 | -3.12 | -0.06 | -6.23 | -0.54 | -1.00 |
| 2014 | -0.04 | 1.84 | -1.03 | -0.16 | -4.60 | 1.79 | 1.36 |
| 2015 | -0.36 | 0.39 | -2.07 | -0.38 | -4.72 | 0.74 | 0.29 |
| 2016 | -0.34 | -0.20 | -2.13 | -0.34 | -4.05 | -0.80 | -1.20 |
| 2017 | 0.17 | 1.02 | -0.84 | -0.12 | -4.51 | -1.31 | -1.69 |
| 2018 | 1.93 | 2.25 | 0.42 | 3.12 | -2.91 | 2.79 | 2.45 |
| 2019 | 0.31 | -0.19 | -1.99 | 0.60 | -4.91 | 0.28 | -0.07 |
| 2020 | 1.18 | 0.44 | -0.46 | 1.08 | -1.76 | 0.59 | 0.29 |
| 2021 | 0.02 | -0.37 | -1.59 | -0.07 | -4.00 | -0.37 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.45

- Top 1% of name-days: -39% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.58% against 0.58%).
- Against the market: long side 0.28% a year (Sharpe 0.35), short side 0.30% (Sharpe 0.35; positive = its names lagged the market); long share 49%. Raw: long 3.53%, short -2.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.27% | 0.37 | 0.19 |
| mid | 49% | 0.28% | 0.37 | 0.18 |
| high | 5% | 0.03% | 0.05 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.046% | -7.9% | 541 |
| STRP@2013-08-01 | STRP | -0.041% | -7.1% | 306 |
| AVII@2004-01-02 | SRPT | -0.030% | -5.1% | 1252 |
| SEDG@2015-03-26 | SEDG | 0.029% | 4.9% | 639 |
| CODX@2017-07-12 | CODX | -0.027% | -4.7% | 237 |
| TSLA@2010-06-29 | TSLA | -0.027% | -4.5% | 1303 |
| ASPS@2009-08-10 | ASPS | 0.026% | 4.5% | 1194 |
| SAGE@2014-07-18 | SAGE | 0.026% | 4.5% | 732 |
| BZH@2004-01-02 | BZH | 0.025% | 4.3% | 1237 |
| ISIS@2004-01-02 | IONS | -0.025% | -4.3% | 1356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00113 | 151.2% | -0.1705% | -2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00140 | 114.4% | -0.1603% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1533% | 2.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00128 | 103.9% | 0.1332% | 2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00094 | 140.1% | 0.1323% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00093 | 130.0% | 0.1208% | 2.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00120 | 87.3% | -0.1046% | -1.8% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00167 | 60.2% | 0.1004% | 1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00100 | 99.8% | 0.1000% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00113 | 87.7% | -0.0988% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.28% against 0.26%).
- Against the market: long side 0.28% a year (Sharpe 0.69), short side -0.02% (Sharpe -0.06; positive = its names lagged the market); long share 109%. Raw: long 2.36%, short -2.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.21% | 0.61 | 0.04 |
| mid | 36% | 0.09% | 0.29 | 0.04 |
| high | -18% | -0.05% | -0.17 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.018% | -6.9% | 284 |
| RUBI@2014-04-02 | MGNI | 0.016% | 6.3% | 96 |
| SAGE@2014-07-18 | SAGE | 0.014% | 5.3% | 170 |
| EGY@2004-07-21 | EGY | 0.014% | 5.2% | 95 |
| CWEI@2004-01-02 | CWEI | -0.013% | -5.2% | 165 |
| EXAS@2004-01-02 | EXAS | -0.013% | -5.2% | 310 |
| GEB@2004-01-02 | INO | -0.013% | -5.1% | 159 |
| RDUS@2014-06-06 | RDUS | 0.012% | 4.6% | 173 |
| LRN@2007-12-13 | LRN | 0.012% | 4.5% | 310 |
| SA@2004-04-20 | SA | 0.012% | 4.5% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00113 | 87.7% | -0.0988% | -3.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00091 | 101.1% | -0.0916% | -3.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00116 | -75.5% | -0.0877% | -3.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00091 | 96.0% | -0.0871% | -3.4% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00163 | 50.1% | 0.0818% | 3.2% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00147 | 51.7% | 0.0759% | 2.9% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00108 | -61.9% | -0.0668% | -2.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00105 | 62.5% | -0.0657% | -2.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | 0.00114 | -57.2% | -0.0654% | -2.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00090 | 72.5% | 0.0651% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.28 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **63,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
