# r2_nw7_large_move_no_news_reversal

Minus z[k] (industry-adjusted move of session k over sigma63) where |z[k]| >= 2.5 and no non-LIST article is in the close-to-close windows of k-1 and k nor known by 15:30 of k+1; decayed linearly over rows k+1 .. k+10 (catalogue variant a), standardised among live event names.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.84** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.56 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.93 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 20% / -1% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 1.09% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.59 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.03 | -0.00 |
| residual Sharpe after momentum and reversal | 0.56 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.66 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 2.68 | 2.57 |
| P&L t-stat, gross, unsmoothed | -0.10 | -0.01 |
| Sharpe, gross, best-net half-life | 0.79 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.31 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.84 | **0.56** | -0.03 | 0.29 | 0.23 |
| unsmoothed (h0) | -0.03 | -0.47 | 0.07 | 0.66 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.20 | -0.03 | -0.09 | 0.06 | 0.18 | -0.12 | -0.44 | 0.07 | -0.14 | 0.08 | 0.15 | 0.19 | 0.14 | 0.08 | 0.31 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.03 | -6.41% | 5.99% | 47.5% |
| 2 | -0.54 | 0.24 | -2.44% | 3.29% | 26.1% |
| 5 | -0.19 | 0.49 | -0.66% | 2.12% | 16.8% |
| 10 | 0.09 | 0.70 | 0.26% | 1.41% | 11.2% |
| 20 | 0.34 | 0.84 | 0.77% | 0.92% | 7.3% |
| 40 | 0.36 | 0.79 | 0.73% | 0.64% | 5.0% |
| 60 | 0.34 | 0.74 | 0.66% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.21 | 0.17 | 0.19 | 0.15 | 0.15 | 0.15 | 0.16 | 0.13 | 0.18 | 0.18 | 0.17 | 0.10 | 0.11 | 0.04 | 0.06 | 0.09 | 0.14 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.35 | -0.37 | 0.86 | -0.78 | 0.26 | -0.32 |
| 2013 | 0.06 | -0.61 | -1.39 | -1.60 | -3.86 | -0.79 | -1.42 |
| 2014 | -0.11 | 0.38 | -0.25 | -0.95 | -2.27 | 0.03 | -0.47 |
| 2015 | 0.13 | 1.31 | 0.74 | 0.91 | -0.48 | 1.34 | 0.87 |
| 2016 | 0.23 | 0.45 | -0.22 | -0.04 | -1.31 | 0.56 | -0.02 |
| 2017 | 0.09 | -0.14 | -0.77 | -1.86 | -3.24 | 0.31 | -0.21 |
| 2018 | 0.40 | 1.03 | 0.25 | 1.27 | -0.39 | 1.08 | 0.46 |
| 2019 | 0.11 | 1.50 | 0.95 | -1.58 | -2.65 | 1.25 | 0.75 |
| 2020 | 0.24 | 0.85 | 0.58 | 0.45 | -0.22 | 0.96 | 0.72 |
| 2021 | 0.50 | 3.14 | 2.63 | 1.44 | 0.35 | 2.68 | 2.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.84

- Top 1% of name-days: 23% of the gross P&L (20% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.05% against 1.93%).
- Against the market: long side 0.69% a year (Sharpe 0.43), short side 1.25% (Sharpe 0.87; positive = its names lagged the market); long share 36%. Raw: long 8.55%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.37% | 0.29 | 0.39 |
| mid | 51% | 0.99% | 0.79 | 0.35 |
| high | 30% | 0.58% | 0.62 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.057% | -2.9% | 943 |
| TMSTw@2014-06-19 | TMST | 0.049% | 2.5% | 1174 |
| PBYI@2012-10-19 | PBYI | -0.047% | -2.4% | 1704 |
| SSW@2005-08-09 | ATCO | 0.046% | 2.4% | 2517 |
| AT@2010-07-23 | AT | -0.045% | -2.3% | 311 |
| AER@2006-11-21 | AER | -0.044% | -2.3% | 2517 |
| VNDA@2006-04-12 | VNDA | 0.042% | 2.2% | 2057 |
| CSIQ@2006-11-09 | CSIQ | 0.040% | 2.1% | 1784 |
| DNLI@2017-12-08 | DNLI | 0.040% | 2.1% | 703 |
| SM@2004-01-02 | SM | -0.039% | -2.0% | 1997 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00230 | 172.2% | -0.3957% | -2.0% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00597 | -60.0% | -0.3584% | -1.9% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | 0.01981 | 15.9% | 0.3156% | 1.6% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00850 | 36.2% | 0.3080% | 1.6% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00744 | 41.2% | -0.3063% | -1.6% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.00725 | -40.3% | 0.2922% | 1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00290 | 95.9% | 0.2783% | 1.4% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00399 | -69.3% | -0.2768% | -1.4% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00502 | 50.6% | 0.2537% | 1.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00365 | 68.1% | -0.2484% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1241% of the gross P&L (16% of the absolute contributions); top 10 names: 634%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.73% against -0.17%).
- Against the market: long side -1.16% a year (Sharpe -0.30), short side 1.02% (Sharpe 0.27; positive = its names lagged the market); long share 814%. Raw: long 6.77%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1376% | -2.40% | -0.66 | 0.41 |
| mid | -697% | 1.21% | 0.40 | 0.34 |
| high | -579% | 1.01% | 0.50 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.274% | -157.5% | 185 |
| IMGN@2004-01-02 | IMGN | -0.267% | 153.5% | 173 |
| CVT@2013-08-09 |  | -0.226% | 129.9% | 31 |
| AVN@2004-01-02 | AVNR | -0.194% | 111.3% | 10 |
| WVE@2015-11-11 | WVE | -0.185% | 105.9% | 123 |
| OSG@2004-01-02 | OSG | -0.179% | 103.0% | 39 |
| DLX@2004-01-02 | DLX | -0.176% | 100.8% | 269 |
| CRON@2018-02-27 | CRON | 0.172% | -98.5% | 82 |
| PCRX@2011-02-03 | PCRX | -0.164% | 94.1% | 227 |
| LGND@2004-01-02 | LGND | -0.160% | 91.7% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.05482 | -46.8% | -2.5669% | 147.5% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.03251 | 65.4% | -2.1264% | 122.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.02461 | 85.3% | -2.0995% | 120.7% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.09536 | -15.4% | 1.4700% | -84.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01363 | -87.3% | -1.1903% | 68.4% | yes |
| 2020-05-18 | SOI@2017-05-12 | SOI | 0.09108 | 12.8% | 1.1647% | -66.9% |  |
| 2020-05-06 | INSP@2004-01-02 | BCOR | 0.06510 | -17.6% | -1.1456% | 65.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01742 | -62.2% | -1.0825% | 62.2% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.03171 | 33.8% | -1.0719% | 61.6% |  |
| 2020-06-18 | SGMO@2004-01-02 | SGMO | -0.07802 | -13.2% | 1.0283% | -59.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.24 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **51,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
