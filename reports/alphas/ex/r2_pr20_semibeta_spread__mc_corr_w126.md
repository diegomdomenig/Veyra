# r2_pr20_semibeta_spread__mc_corr_w126

As __mc_corr over 126 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 13% / 34% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.39 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.25 | 0.25 |
| residual Sharpe after momentum and reversal | 0.08 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.43 |
| rank IC x 100 | 0.27 | 0.41 |
| IC t-stat | 2.70 | 3.21 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.80 |
| Sharpe, gross, best-net half-life | 0.36 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.15 |
| best-net half-life | 60 | 40 |
| style R² | 0.40 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.08** | 0.23 | 0.07 | 0.26 |
| unsmoothed (h0) | 0.25 | -0.17 | 0.23 | 0.16 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.00 | 0.21 | 0.12 | -0.11 | 0.17 | 0.47 | -0.14 | 0.41 | 0.04 | -0.27 | -0.23 | -0.20 | -0.17 | 0.35 | 0.40 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.25 | -0.29% | 0.58% | 4.6% |
| 2 | -0.14 | 0.21 | -0.30% | 0.52% | 4.1% |
| 5 | -0.09 | 0.25 | -0.19% | 0.47% | 3.7% |
| 10 | -0.03 | 0.30 | -0.05% | 0.42% | 3.3% |
| 20 | 0.03 | 0.34 | 0.07% | 0.37% | 2.9% |
| 40 | 0.07 | 0.36 | 0.15% | 0.33% | 2.6% |
| 60 | 0.09 | 0.36 | 0.18% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.24 | 0.22 | 0.22 | 0.24 | 0.21 | 0.22 | 0.23 | 0.23 | 0.23 | 0.21 | 0.21 | 0.24 | 0.24 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.39 | 0.00 | -0.18 | -0.78 | 0.39 | 0.00 |
| 2013 | 0.08 | 0.49 | 0.06 | 0.03 | -0.62 | 0.49 | 0.06 |
| 2014 | -0.17 | -0.78 | -1.14 | -0.84 | -1.37 | -0.78 | -1.14 |
| 2015 | 0.43 | 0.79 | 0.48 | 0.59 | 0.20 | 0.79 | 0.48 |
| 2016 | 0.25 | -1.45 | -1.67 | -0.52 | -0.91 | -1.45 | -1.67 |
| 2017 | 0.96 | 1.91 | 1.60 | 1.52 | 1.01 | 1.91 | 1.60 |
| 2018 | -0.30 | -0.28 | -0.70 | -0.74 | -1.33 | -0.28 | -0.70 |
| 2019 | 0.12 | 0.71 | 0.35 | 0.59 | -0.01 | 0.71 | 0.35 |
| 2020 | 0.89 | 1.31 | 1.08 | 1.36 | 1.13 | 1.31 | 1.08 |
| 2021 | 0.37 | 0.45 | 0.28 | -0.38 | -0.66 | 0.45 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -24% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.69% against 0.75%).
- Against the market: long side 0.30% a year (Sharpe 0.24), short side 0.45% (Sharpe 0.44; positive = its names lagged the market); long share 40%. Raw: long 8.16%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | -0.45% | -0.45 | 0.35 |
| mid | 81% | 0.60% | 0.54 | 0.33 |
| high | 80% | 0.60% | 0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.043% | 5.8% | 2331 |
| PBYI@2012-10-19 | PBYI | 0.037% | 4.9% | 1951 |
| GME@2004-01-02 | GME | 0.036% | 4.8% | 2285 |
| SSYS@2004-01-02 | SSYS | -0.035% | -4.7% | 2517 |
| APPY@2007-08-28 | RIOT | 0.032% | 4.3% | 439 |
| PI@2016-07-21 | PI | 0.029% | 3.8% | 1113 |
| SQ@2015-11-19 | SQ | 0.029% | 3.8% | 1279 |
| SDRL@2010-04-15 | SDRL | 0.028% | 3.8% | 1151 |
| STM@2004-01-02 | STM | 0.028% | 3.7% | 2517 |
| ANGI@2011-11-17 | ANGI | 0.025% | 3.4% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3013% | 4.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00355 | 68.6% | -0.2435% | -3.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00136 | 110.5% | 0.1503% | 2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00152 | 98.0% | -0.1485% | -2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00144 | 101.1% | 0.1459% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1305% | -1.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00149 | 83.4% | 0.1246% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00062 | 199.7% | -0.1244% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1162% | 1.6% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00183 | 61.9% | 0.1135% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -42% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.55% against 0.54%).
- Against the market: long side 0.23% a year (Sharpe 0.18), short side 0.32% (Sharpe 0.28; positive = its names lagged the market); long share 42%. Raw: long 8.09%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | -0.31% | -0.32 | 0.34 |
| mid | 110% | 0.60% | 0.54 | 0.34 |
| high | 47% | 0.25% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.031% | 5.7% | 2331 |
| AMC@2013-12-18 | AMC | -0.028% | -5.2% | 1491 |
| RCII@2004-01-02 | RCII | -0.027% | -5.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.027% | 4.9% | 1532 |
| IRBT@2005-11-09 | IRBT | 0.026% | 4.7% | 2517 |
| SQ@2015-11-19 | SQ | 0.026% | 4.7% | 1279 |
| SIG@2004-11-16 | SIG | 0.025% | 4.5% | 2517 |
| IMMU@2004-01-02 |  | -0.025% | -4.5% | 926 |
| VIA.B@2004-01-02 | VIAC | -0.025% | -4.5% | 2517 |
| MED@2004-01-02 | MED | -0.024% | -4.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00241 | 68.6% | -0.1655% | -3.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1443% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1256% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00070 | 171.6% | 0.1199% | 2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1131% | -2.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00091 | 110.5% | 0.1002% | 1.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00151 | 65.2% | -0.0981% | -1.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00115 | 83.4% | 0.0961% | 1.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00112 | 84.4% | 0.0947% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00064 | 145.0% | 0.0929% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.36 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **11,650**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
