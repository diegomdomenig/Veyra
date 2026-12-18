# r2_in27_stake_depletion

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.05 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.38 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -179% / 12% / 12% |
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -1.58 |
| IC t-stat (Newey-West, 10 lags) | -4.87 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0029 / -3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.85 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / -0.38% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | 0.01 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.28 | 0.01 |
| residual Sharpe after momentum and reversal | 0.05 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.38 | -0.09 |
| rank IC x 100 | -0.50 | -0.64 |
| IC t-stat | -4.87 | -4.62 |
| P&L t-stat, gross, unsmoothed | -0.85 | 0.02 |
| Sharpe, gross, best-net half-life | -0.26 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.18 |
| best-net half-life | 40 | 5 |
| style R² | 0.67 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.26 | **0.05** | -0.32 | -0.02 | 0.49 |
| unsmoothed (h0) | -0.28 | 0.07 | -0.34 | -0.04 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.17 | -0.08 | 0.06 | -0.08 | -0.62 | 0.04 | -0.58 | -0.02 | 0.45 | 0.44 | 0.31 | 0.39 | -0.40 | 0.67 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.28 | -1.20% | 0.37% | 2.9% |
| 2 | -0.54 | -0.27 | -1.13% | 0.31% | 2.5% |
| 5 | -0.53 | -0.27 | -1.09% | 0.29% | 2.3% |
| 10 | -0.52 | -0.26 | -1.07% | 0.27% | 2.2% |
| 20 | -0.51 | -0.26 | -1.04% | 0.26% | 2.1% |
| 40 | -0.51 | -0.26 | -1.03% | 0.26% | 2.0% |
| 60 | -0.52 | -0.27 | -1.05% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.50 | -0.49 | -0.49 | -0.49 | -0.49 | -0.48 | -0.48 | -0.48 | -0.48 | -0.48 | -0.47 | -0.48 | -0.48 | -0.48 | -0.48 | -0.48 | -0.48 | -0.48 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.54 | 0.17 | 0.57 | 0.13 | 0.60 | 0.24 |
| 2013 | -0.19 | 0.27 | -0.21 | 0.25 | -0.32 | 0.37 | -0.10 |
| 2014 | -0.70 | -1.38 | -1.76 | -1.62 | -2.07 | -1.30 | -1.68 |
| 2015 | -0.96 | -1.48 | -1.75 | -1.60 | -1.91 | -1.53 | -1.80 |
| 2016 | 0.28 | 2.31 | 2.05 | 2.40 | 2.08 | 2.22 | 1.97 |
| 2017 | -0.65 | -1.46 | -1.82 | -1.24 | -1.67 | -1.40 | -1.76 |
| 2018 | -0.58 | -1.11 | -1.40 | -1.03 | -1.36 | -1.21 | -1.49 |
| 2019 | -0.43 | 0.88 | 0.64 | 1.07 | 0.78 | 0.81 | 0.56 |
| 2020 | -1.04 | -1.30 | -1.48 | -1.28 | -1.48 | -1.39 | -1.57 |
| 2021 | -0.45 | 0.11 | -0.09 | -0.12 | -0.37 | 0.20 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.26

- Top 1% of name-days: -179% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.76% against -0.53%).
- Against the market: long side -0.16% a year (Sharpe -0.16), short side -0.37% (Sharpe -0.28; positive = its names lagged the market); long share 30%. Raw: long 7.70%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -99% | 0.53% | 0.52 | 0.33 |
| mid | 162% | -0.86% | -0.76 | 0.33 |
| high | 37% | -0.20% | -0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.047% | -8.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.042% | 7.9% | 1471 |
| TSLA@2010-06-29 | TSLA | 0.039% | -7.4% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.038% | 7.2% | 985 |
| MHO@2004-01-02 | MHO | -0.037% | 7.0% | 2517 |
| BAS@2005-12-09 | BAS | 0.035% | -6.7% | 1383 |
| SCST@2004-01-02 | SAIA | -0.035% | 6.6% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.034% | 6.4% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.033% | -6.3% | 2517 |
| TTD@2016-09-21 | TTD | -0.032% | 6.1% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00141 | 295.4% | 0.4153% | -7.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00182 | 146.0% | -0.2658% | 5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1537% | -2.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00172 | -87.3% | 0.1504% | -2.8% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00085 | 172.2% | 0.1465% | -2.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00144 | -82.8% | 0.1195% | -2.3% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1184% | -2.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00131 | -86.4% | 0.1134% | -2.1% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00128 | -84.5% | 0.1082% | -2.0% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00106 | 99.8% | 0.1059% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: -141% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.80% against -0.58%).
- Against the market: long side -0.22% a year (Sharpe -0.22), short side -0.36% (Sharpe -0.28; positive = its names lagged the market); long share 37%. Raw: long 7.65%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -97% | 0.57% | 0.58 | 0.33 |
| mid | 149% | -0.87% | -0.77 | 0.33 |
| high | 48% | -0.28% | -0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.045% | -7.8% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.039% | -6.7% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.039% | 6.7% | 985 |
| BOOT@2014-10-30 | BOOT | -0.038% | 6.5% | 1471 |
| SCST@2004-01-02 | SAIA | -0.037% | 6.4% | 2517 |
| MHO@2004-01-02 | MHO | -0.036% | 6.2% | 2517 |
| BAS@2005-12-09 | BAS | 0.033% | -5.6% | 1383 |
| SIVB@2004-01-02 | SIVB | -0.032% | 5.5% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.032% | -5.5% | 2517 |
| TTD@2016-09-21 | TTD | -0.031% | 5.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00137 | 295.4% | 0.4042% | -6.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00192 | 146.0% | -0.2799% | 4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1482% | -2.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00166 | -87.3% | 0.1450% | -2.5% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1372% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1242% | -2.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00141 | -82.8% | 0.1165% | -2.0% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00133 | -86.4% | 0.1146% | -2.0% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00132 | -84.5% | 0.1113% | -1.9% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00122 | -85.4% | 0.1045% | -1.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.52 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **63,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
