# r2_nw4_overnight_news_gap_drift__ctrl_nonews

Contrast: the main's gap score where no article of any kind is known by 15:30 of t (|g| >= 1, held 3).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.03 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.20 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 16% / -73% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -3.49 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0037 / -3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.61 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.15 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.30 |
| residual Sharpe after momentum and reversal | 0.03 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.13 |
| rank IC x 100 | -0.24 | -0.37 |
| IC t-stat | -3.49 | -3.58 |
| P&L t-stat, gross, unsmoothed | -0.48 | -1.05 |
| Sharpe, gross, best-net half-life | -0.29 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.12 | **0.03** | 0.06 | -0.12 | 0.11 |
| unsmoothed (h0) | -0.15 | -0.01 | 0.01 | -0.13 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.06 | -0.05 | -0.00 | 0.06 | 0.27 | 0.13 | 0.04 | 0.10 | -0.09 | -0.13 | -0.17 | -0.12 | 0.02 | 0.13 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.56 | -0.15 | -11.86% | 11.22% | 89.0% |
| 2 | -3.29 | -0.29 | -6.52% | 5.69% | 45.2% |
| 5 | -2.23 | -0.16 | -3.91% | 3.38% | 26.9% |
| 10 | -1.61 | -0.12 | -2.66% | 2.21% | 17.5% |
| 20 | -1.24 | -0.17 | -1.98% | 1.46% | 11.6% |
| 40 | -1.05 | -0.25 | -1.67% | 1.02% | 8.1% |
| 60 | -0.98 | -0.29 | -1.57% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.19 | -0.13 | -0.05 | 0.12 | 0.08 | 0.02 | -0.04 | -0.02 | 0.03 | 0.06 | -0.02 | -0.09 | 0.07 | 0.12 | -0.00 | -0.09 | -0.08 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.53 | -1.76 | 1.58 | -3.90 | -0.37 | -1.28 |
| 2013 | -0.23 | 0.88 | -1.26 | 1.08 | -5.14 | -0.60 | -1.52 |
| 2014 | -0.24 | 0.53 | -1.17 | -0.09 | -5.48 | -0.61 | -1.37 |
| 2015 | -0.26 | 0.36 | -0.90 | -0.06 | -4.21 | 0.54 | 0.02 |
| 2016 | -0.24 | -0.92 | -2.72 | -0.80 | -5.26 | -1.75 | -2.48 |
| 2017 | -0.30 | 0.37 | -1.41 | -0.17 | -5.50 | 0.59 | -0.18 |
| 2018 | -0.14 | -1.63 | -3.54 | 0.29 | -4.73 | -1.31 | -2.16 |
| 2019 | 0.20 | -0.37 | -1.95 | -0.69 | -5.71 | -0.97 | -1.66 |
| 2020 | -0.84 | -0.78 | -1.70 | -0.93 | -3.72 | 0.28 | -0.28 |
| 2021 | -0.45 | 0.32 | -1.04 | -0.51 | -4.53 | 0.48 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.12

- Top 1% of name-days: -122% of the gross P&L (16% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.32% against -0.20%).
- Against the market: long side -0.35% a year (Sharpe -0.32), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 169%. Raw: long 7.53%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -178% | 0.36% | 0.36 | 0.37 |
| mid | 124% | -0.25% | -0.26 | 0.33 |
| high | 154% | -0.31% | -0.40 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.050% | -24.7% | 1828 |
| ITCI@2014-01-31 | ITCI | 0.048% | -23.5% | 1516 |
| SWIR@2004-01-02 | SWIR | -0.040% | 19.5% | 1887 |
| GLNG@2004-01-02 | GLNG | 0.040% | -19.4% | 2517 |
| LXU@2004-01-02 | LXU | -0.039% | 19.2% | 1592 |
| ALLK@2018-07-19 | ALLK | -0.039% | 18.9% | 610 |
| RETA@2016-05-26 | RETA | 0.035% | -16.9% | 775 |
| CWEI@2004-01-02 |  | 0.032% | -15.7% | 1340 |
| EDIT@2016-02-03 | EDIT | 0.032% | -15.7% | 1219 |
| HIIQ@2013-02-08 |  | 0.031% | -15.1% | 753 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00400 | 110.5% | -0.4419% | 21.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00210 | 193.5% | 0.4071% | -20.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 230.9% | 0.3368% | -16.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00336 | -81.2% | -0.2727% | 13.4% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00142 | 170.8% | 0.2423% | -11.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00355 | 57.0% | 0.2024% | -9.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1985% | 9.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00227 | -87.3% | 0.1982% | -9.7% | yes |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00267 | 72.4% | 0.1930% | -9.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00196 | 95.9% | 0.1878% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -260% of the gross P&L (13% of the absolute contributions); top 10 names: -105%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.48% against -0.39%).
- Against the market: long side -0.80% a year (Sharpe -0.41), short side 0.41% (Sharpe 0.22; positive = its names lagged the market); long share 205%. Raw: long 7.07%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | 0.26% | 0.16 | 0.38 |
| mid | 40% | -0.16% | -0.10 | 0.33 |
| high | 127% | -0.50% | -0.39 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.106% | -27.0% | 330 |
| WVE@2015-11-11 | WVE | -0.075% | 19.1% | 160 |
| STMP@2004-01-02 | STMP | 0.073% | -18.6% | 205 |
| MGNX@2013-10-10 | MGNX | 0.069% | -17.7% | 414 |
| VNDA@2006-04-12 | VNDA | 0.069% | -17.6% | 361 |
| UCTT@2004-03-25 | UCTT | 0.060% | -15.3% | 261 |
| ADMS@2014-04-10 | ADMS | 0.056% | -14.3% | 115 |
| CVM@2004-01-02 | CVM | -0.056% | 14.2% | 212 |
| ECOM@2013-05-23 | ECOM | 0.055% | -14.1% | 43 |
| EDIT@2016-02-03 | EDIT | 0.055% | -14.0% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00327 | 230.9% | 0.7545% | -19.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00792 | 72.4% | 0.5731% | -14.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00577 | 95.9% | 0.5536% | -14.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00613 | -87.3% | 0.5352% | -13.7% | yes |
| 2015-11-06 | ECOM@2013-05-23 | ECOM | 0.01151 | 45.0% | 0.5180% | -13.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00291 | 172.2% | -0.5006% | 12.8% |  |
| 2019-12-16 | WVE@2015-11-11 | WVE | 0.00898 | -55.3% | -0.4969% | 12.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00671 | -73.9% | -0.4962% | 12.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00331 | 130.0% | 0.4301% | -11.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00500 | -84.5% | -0.4225% | 10.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.20 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **42,100**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
