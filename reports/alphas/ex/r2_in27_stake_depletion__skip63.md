# r2_in27_stake_depletion__skip63

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); numerator: sales with K in (t - 252, t - 63] only, the last 63 sessions removed (doubt clause; denominator unchanged).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.43 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -178% / 12% / -15% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -1.69 |
| IC t-stat (Newey-West, 10 lags) | -5.14 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.04 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.39 | -0.09 |
| residual Sharpe after momentum and reversal | -0.04 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.43 | -0.17 |
| rank IC x 100 | -0.49 | -0.64 |
| IC t-stat | -5.14 | -4.89 |
| P&L t-stat, gross, unsmoothed | -1.16 | -0.27 |
| Sharpe, gross, best-net half-life | -0.27 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.62 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.27 | **-0.04** | -0.24 | -0.02 | 0.33 |
| unsmoothed (h0) | -0.39 | -0.10 | -0.27 | -0.05 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | -0.14 | -0.10 | 0.05 | -0.06 | -0.52 | 0.03 | -0.61 | 0.01 | 0.44 | 0.43 | 0.29 | 0.38 | -0.39 | 0.62 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.39 | -1.41% | 0.41% | 3.2% |
| 2 | -0.65 | -0.34 | -1.24% | 0.34% | 2.7% |
| 5 | -0.61 | -0.32 | -1.17% | 0.31% | 2.5% |
| 10 | -0.59 | -0.30 | -1.12% | 0.29% | 2.3% |
| 20 | -0.56 | -0.28 | -1.05% | 0.28% | 2.2% |
| 40 | -0.55 | -0.27 | -1.03% | 0.26% | 2.1% |
| 60 | -0.56 | -0.29 | -1.06% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.48 | -0.47 | -0.46 | -0.46 | -0.46 | -0.45 | -0.45 | -0.45 | -0.46 | -0.46 | -0.45 | -0.45 | -0.45 | -0.45 | -0.46 | -0.45 | -0.45 | -0.45 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | 0.82 | 0.46 | 0.20 | -0.29 | 0.82 | 0.46 |
| 2013 | -0.14 | 0.19 | -0.31 | 0.02 | -0.63 | 0.19 | -0.31 |
| 2014 | -0.74 | -1.23 | -1.64 | -1.81 | -2.33 | -1.23 | -1.64 |
| 2015 | -0.81 | -1.45 | -1.76 | -1.38 | -1.74 | -1.45 | -1.76 |
| 2016 | 0.14 | 1.85 | 1.60 | 1.88 | 1.53 | 1.85 | 1.60 |
| 2017 | -0.63 | -1.46 | -1.85 | -1.66 | -2.16 | -1.46 | -1.85 |
| 2018 | -0.49 | -1.33 | -1.63 | -1.11 | -1.50 | -1.33 | -1.63 |
| 2019 | -0.44 | 0.71 | 0.44 | 0.82 | 0.49 | 0.71 | 0.44 |
| 2020 | -1.00 | -1.69 | -1.91 | -1.58 | -1.82 | -1.69 | -1.91 |
| 2021 | -0.45 | 0.44 | 0.25 | 0.20 | -0.06 | 0.44 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.27

- Top 1% of name-days: -178% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.79% against -0.52%).
- Against the market: long side -0.17% a year (Sharpe -0.18), short side -0.36% (Sharpe -0.29; positive = its names lagged the market); long share 32%. Raw: long 7.70%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -84% | 0.44% | 0.45 | 0.33 |
| mid | 151% | -0.79% | -0.73 | 0.33 |
| high | 32% | -0.17% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.044% | -8.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.042% | 8.0% | 985 |
| AVII@2004-01-02 | SRPT | 0.040% | -7.7% | 2328 |
| BAS@2005-12-09 | BAS | 0.037% | -7.2% | 1383 |
| MSTR@2004-01-02 | MSTR | 0.035% | -6.8% | 2507 |
| SIVB@2004-01-02 | SIVB | -0.035% | 6.6% | 2517 |
| TTD@2016-09-21 | TTD | -0.034% | 6.6% | 1070 |
| BOOT@2014-10-30 | BOOT | -0.034% | 6.6% | 1471 |
| CREE@2004-01-02 | WOLF | 0.033% | -6.4% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.033% | -6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00143 | 295.4% | 0.4239% | -8.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00109 | 199.7% | 0.2186% | -4.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00148 | 146.0% | -0.2158% | 4.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1732% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1498% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1487% | -2.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00168 | -87.3% | 0.1470% | -2.8% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00143 | 95.2% | 0.1365% | -2.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00148 | -82.8% | 0.1223% | -2.4% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00133 | -86.4% | 0.1147% | -2.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: -90% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -0.99% against -0.75%).
- Against the market: long side -0.33% a year (Sharpe -0.36), short side -0.42% (Sharpe -0.34; positive = its names lagged the market); long share 44%. Raw: long 7.53%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | 0.35% | 0.39 | 0.33 |
| mid | 126% | -0.95% | -0.90 | 0.33 |
| high | 21% | -0.15% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | 0.043% | -5.7% | 2427 |
| NVDA@2004-01-02 | NVDA | 0.042% | -5.6% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.040% | 5.3% | 985 |
| BAS@2005-12-09 | BAS | 0.035% | -4.6% | 1383 |
| SIVB@2004-01-02 | SIVB | -0.034% | 4.5% | 2517 |
| GME@2004-01-02 | GME | 0.032% | -4.3% | 2285 |
| SCST@2004-01-02 | SAIA | -0.032% | 4.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.032% | -4.2% | 2517 |
| AMC@2013-12-18 | AMC | 0.032% | -4.2% | 1491 |
| UNFI@2004-01-02 | UNFI | 0.031% | -4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00135 | 295.4% | 0.4002% | -5.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00196 | 146.0% | -0.2855% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1910% | -2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1520% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00159 | 95.2% | 0.1513% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1388% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1295% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00119 | 103.9% | 0.1234% | -1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1195% | -1.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00133 | -86.4% | 0.1152% | -1.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.54 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **64,185**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
