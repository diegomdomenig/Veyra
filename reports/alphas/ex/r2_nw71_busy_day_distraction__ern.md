# r2_nw71_busy_day_distraction__ern

Post-hoc: the paper's setting: z[k] B[k] on names with a NARROW earnings article in the close-to-close window of k, |z| >= 0.5, decayed over rows k+1 .. k+10.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 14% / 17% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.37 |
| residual Sharpe after momentum and reversal | 0.30 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.55 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.38 | 1.72 |
| P&L t-stat, gross, unsmoothed | -1.22 | -1.10 |
| Sharpe, gross, best-net half-life | 0.45 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.30** | 0.33 | -0.02 | 0.59 |
| unsmoothed (h0) | -0.40 | -0.25 | 0.16 | -0.34 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.12 | 0.03 | -0.03 | -0.08 | 0.71 | 0.01 | 0.25 | 0.23 | -0.30 | -0.29 | -0.19 | -0.21 | 0.22 | 0.58 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | -0.40 | -8.48% | 6.39% | 50.7% |
| 2 | -1.50 | -0.41 | -5.03% | 3.39% | 26.9% |
| 5 | -1.14 | -0.18 | -2.57% | 1.90% | 15.1% |
| 10 | -0.71 | 0.06 | -1.28% | 1.14% | 9.1% |
| 20 | -0.36 | 0.22 | -0.63% | 0.76% | 6.0% |
| 40 | -0.06 | 0.38 | -0.11% | 0.56% | 4.5% |
| 60 | 0.06 | 0.45 | 0.12% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.10 | 0.14 | 0.13 | 0.16 | 0.18 | 0.15 | 0.12 | 0.20 | 0.15 | 0.10 | 0.11 | 0.08 | 0.06 | 0.07 | 0.08 | 0.10 | 0.07 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.05 | -0.41 | -1.56 | -3.17 | 0.05 | -0.41 |
| 2013 | -0.02 | 1.70 | 1.16 | 1.16 | -0.78 | 1.70 | 1.16 |
| 2014 | 0.18 | 1.47 | 0.95 | 1.21 | -0.30 | 1.47 | 0.95 |
| 2015 | 0.28 | 0.98 | 0.54 | 0.61 | -1.17 | 0.98 | 0.54 |
| 2016 | 0.21 | -0.08 | -0.53 | 1.15 | -0.33 | -0.08 | -0.53 |
| 2017 | -0.11 | 0.78 | 0.35 | -1.43 | -3.18 | 0.78 | 0.35 |
| 2018 | 0.04 | 0.77 | 0.36 | -0.74 | -2.35 | 0.77 | 0.36 |
| 2019 | 0.13 | -0.58 | -0.96 | -1.22 | -2.82 | -0.58 | -0.96 |
| 2020 | 0.05 | -0.52 | -0.77 | -1.61 | -2.47 | -0.52 | -0.77 |
| 2021 | 0.29 | 1.40 | 1.05 | -0.53 | -1.82 | 1.40 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: -122% of the gross P&L (14% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.91% against 0.87%).
- Against the market: long side 1.09% a year (Sharpe 0.81), short side -0.21% (Sharpe -0.20; positive = its names lagged the market); long share 125%. Raw: long 8.96%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.44% | 0.46 | 0.34 |
| mid | 20% | 0.17% | 0.18 | 0.34 |
| high | 30% | 0.26% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGPI@2004-01-02 | MGPI | 0.043% | 5.0% | 1298 |
| ENPH@2012-03-30 | ENPH | 0.038% | 4.4% | 962 |
| CD@2004-01-02 | CAR | -0.035% | -4.0% | 2517 |
| CLF@2004-01-02 | CLF | -0.034% | -3.9% | 2223 |
| APHA@2018-11-02 |  | 0.034% | 3.9% | 95 |
| ZS@2018-03-16 | ZS | 0.033% | 3.8% | 715 |
| UBNT@2011-10-14 | UI | 0.033% | 3.8% | 2300 |
| HZNP@2011-07-28 | HZNP | 0.033% | 3.8% | 1965 |
| VSTO@2015-02-10 | VSTO | -0.032% | -3.7% | 1419 |
| DXCM@2005-04-14 | DXCM | 0.032% | 3.6% | 2479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00276 | -91.8% | -0.2532% | -2.9% | yes |
| 2020-03-16 | SGRY@2015-10-01 | SGRY | -0.00792 | -26.8% | 0.2118% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00143 | 146.0% | 0.2086% | 2.4% |  |
| 2021-03-11 | VUZI@2015-01-28 | VUZI | 0.00967 | 20.5% | 0.1983% | 2.3% |  |
| 2019-08-05 | TENB@2018-07-26 | TENB | -0.02051 | -9.6% | 0.1966% | 2.3% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00367 | 52.4% | -0.1925% | -2.2% |  |
| 2021-03-12 | AMRS@2010-09-28 | AMRS | 0.01215 | 14.6% | 0.1774% | 2.0% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | 0.00773 | -22.9% | -0.1770% | -2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1694% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 130.4% | 0.1679% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 97% of the gross P&L (25% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -1.65% against -1.85%).
- Against the market: long side -0.55% a year (Sharpe -0.14), short side -1.30% (Sharpe -0.32; positive = its names lagged the market); long share 30%. Raw: long 7.68%, short -9.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | -2.37% | -0.79 | 0.29 |
| mid | 70% | -1.29% | -0.40 | 0.30 |
| high | -98% | 1.81% | 0.63 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCVL@2004-01-02 | SCVL | -0.348% | 18.8% | 108 |
| SCS@2004-01-02 | SCS | -0.337% | 18.2% | 268 |
| RECN@2004-01-02 | RGP | -0.336% | 18.2% | 287 |
| REVG@2017-01-27 | REVG | -0.324% | 17.6% | 99 |
| ACN@2004-01-02 | ACN | -0.245% | 13.3% | 421 |
| FDS@2004-01-02 | FDS | 0.242% | -13.1% | 396 |
| LE@2014-04-07 | LE | 0.223% | -12.1% | 286 |
| AVAV@2007-01-23 | AVAV | 0.223% | -12.1% | 391 |
| PLCE@2004-01-02 | PLCE | -0.217% | 11.7% | 388 |
| AMBA@2012-10-10 | AMBA | 0.210% | -11.4% | 331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.02294 | 85.2% | -1.9536% | 10.6% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.03156 | 57.4% | 1.8116% | -9.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01737 | -92.8% | -1.6110% | 8.7% | yes |
| 2020-04-01 | SCVL@2004-01-02 | SCVL | 0.07743 | -20.3% | -1.5695% | 8.5% |  |
| 2020-04-06 | VRNT@2004-01-02 | VRNT | -0.13964 | 11.2% | -1.5629% | 8.5% |  |
| 2020-06-24 | ABM@2004-01-02 | ABM | 0.24157 | -6.4% | -1.5507% | 8.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.02923 | 51.2% | 1.4982% | -8.1% |  |
| 2013-03-20 | OMPI@2006-12-14 | OMPI | 0.04967 | 28.2% | 1.4006% | -7.6% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | 0.09916 | -13.8% | -1.3665% | 7.4% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.03681 | 35.6% | -1.3122% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.15 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **81,769**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
