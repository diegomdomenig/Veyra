# r2_ma25_release_day_return_seasonality__rev1_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control (1-day reversal): minus the stock's industry-relative log return of t-1, on the main's eves.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.57** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.59 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.47 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 17% / 2% |
| rank IC (1 session ahead), mean | -0.0046 |
| IC information ratio, annualised | -1.34 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0050 / -1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 7.2% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.61% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.62 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.17 | -0.22 |
| residual Sharpe after momentum and reversal | 0.59 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.54 |
| rank IC x 100 | -0.46 | -0.46 |
| IC t-stat | -1.76 | -1.14 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.75 |
| Sharpe, gross, best-net half-life | 0.57 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.31 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.57 | **0.59** | -0.26 | 0.21 | 0.29 |
| unsmoothed (h0) | -0.17 | -0.30 | 0.01 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.16 | 0.02 | -0.04 | 0.01 | 0.07 | -0.40 | -0.28 | -0.12 | -0.14 | 0.15 | 0.25 | 0.17 | 0.17 | -0.11 | 0.27 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.36 | -0.17 | -3.24% | 3.06% | 24.3% |
| 2 | -1.01 | 0.26 | -2.21% | 2.63% | 20.9% |
| 5 | -0.37 | 0.44 | -0.94% | 1.81% | 14.4% |
| 10 | 0.12 | 0.57 | 0.32% | 0.91% | 7.2% |
| 20 | -0.03 | 0.36 | -0.07% | 0.77% | 6.1% |
| 40 | -0.13 | 0.22 | -0.36% | 0.70% | 5.6% |
| 60 | -0.19 | 0.15 | -0.53% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.46 | -0.30 | -0.01 | 0.17 | 0.04 | 0.00 | -0.08 | 0.02 | -0.47 | -0.36 | 0.43 | 0.23 | 0.68 | -0.23 | 0.52 | -0.17 | 0.12 | 0.03 | -0.10 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.73 | 1.19 | 0.60 | -1.37 | -5.37 | 1.19 | 0.60 |
| 2013 | 1.64 | 0.22 | -0.59 | 2.22 | -3.36 | 0.22 | -0.59 |
| 2014 | -0.88 | 0.18 | -0.38 | -1.04 | -5.19 | 0.18 | -0.38 |
| 2015 | -1.53 | -0.69 | -1.02 | -1.04 | -4.28 | -0.69 | -1.02 |
| 2016 | -0.48 | 1.14 | 0.74 | 0.71 | -2.78 | 1.14 | 0.74 |
| 2017 | 0.05 | -0.54 | -0.99 | 0.23 | -5.21 | -0.54 | -0.99 |
| 2018 | 0.69 | -0.18 | -0.65 | 1.76 | -2.88 | -0.18 | -0.65 |
| 2019 | -0.25 | 1.11 | 0.61 | -0.31 | -4.12 | 1.11 | 0.61 |
| 2020 | -1.27 | 1.50 | 1.13 | -0.48 | -2.58 | 1.50 | 1.13 |
| 2021 | -0.82 | 1.52 | 1.13 | -0.85 | -2.73 | 1.52 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.57

- Top 1% of name-days: 117% of the gross P&L (17% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.18% against 1.49%).
- Against the market: long side 0.86% a year (Sharpe 0.46), short side 0.61% (Sharpe 0.35; positive = its names lagged the market); long share 58%. Raw: long 8.65%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.76% | 0.60 | 0.35 |
| mid | 22% | 0.33% | 0.24 | 0.34 |
| high | 27% | 0.40% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMI@2004-01-02 | OMI | 0.065% | 4.4% | 2357 |
| STRP@2013-08-01 |  | -0.064% | -4.3% | 563 |
| PBYI@2012-10-19 | PBYI | 0.062% | 4.2% | 1946 |
| INHX@2004-06-04 |  | 0.062% | 4.2% | 38 |
| WLL@2004-01-02 | WLL | -0.057% | -3.8% | 2055 |
| BRY@2018-07-26 | BRY | 0.057% | 3.8% | 38 |
| CRBP@2015-04-16 | CRBP | 0.053% | 3.5% | 856 |
| GME@2004-01-02 | GME | -0.050% | -3.4% | 2278 |
| APPY@2007-08-28 | RIOT | -0.050% | -3.4% | 434 |
| ENPH@2012-03-30 | ENPH | -0.048% | -3.2% | 981 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00227 | 295.4% | 0.6693% | 4.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00422 | 140.1% | 0.5919% | 4.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00631 | 76.3% | 0.4814% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00233 | 146.0% | 0.3407% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00257 | 130.4% | 0.3347% | 2.3% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00602 | 52.4% | -0.3157% | -2.1% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00619 | -49.1% | -0.3043% | -2.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00367 | -81.2% | 0.2976% | 2.0% | yes |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00471 | 61.9% | 0.2911% | 2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00232 | 121.7% | 0.2827% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -79% of the gross P&L (12% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.14% against -0.15%).
- Against the market: long side 0.08% a year (Sharpe 0.14), short side -0.22% (Sharpe -0.41; positive = its names lagged the market); long share -52%. Raw: long 2.16%, short -2.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.03% | 0.08 | 0.04 |
| mid | 46% | -0.07% | -0.17 | 0.04 |
| high | 77% | -0.11% | -0.30 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | 25.2% | 284 |
| CCXI@2012-02-08 | CCXI | 0.018% | -11.9% | 59 |
| FSLR@2006-11-17 | FSLR | -0.015% | 10.1% | 310 |
| X@2004-01-02 | X | -0.015% | 9.8% | 310 |
| ASPS@2009-08-10 | ASPS | -0.014% | 9.7% | 272 |
| OSTK@2004-01-02 | OSTK | -0.013% | 9.0% | 270 |
| PI@2016-07-21 | PI | 0.013% | -8.6% | 137 |
| QUAD@2010-07-06 | QUAD | -0.013% | 8.4% | 245 |
| CONN@2004-01-02 | CONN | 0.012% | -8.2% | 241 |
| SYNA@2004-01-02 | SYNA | 0.012% | -7.8% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00146 | 134.8% | -0.1966% | 13.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00199 | 52.9% | 0.1051% | -7.1% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00121 | 79.9% | -0.0968% | 6.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00103 | 86.9% | -0.0891% | 6.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00105 | -84.5% | 0.0886% | -6.0% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00123 | -69.4% | 0.0855% | -5.8% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00130 | -59.5% | 0.0771% | -5.2% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00153 | -50.3% | -0.0769% | 5.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00133 | 57.0% | 0.0756% | -5.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00121 | -61.9% | 0.0752% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.68 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **52,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
