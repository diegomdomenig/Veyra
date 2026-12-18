# r2_in27_stake_depletion__cls

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 252 sessions; stake also counts convertible class A/B/C shares reported as derivatives (no or a zero exercise price; dual-class founders).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.13 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.31 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -269% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -1.58 |
| IC t-stat (Newey-West, 10 lags) | -4.86 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0026 / -3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / -0.31% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | 0.06 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | -0.21 | 0.06 |
| residual Sharpe after momentum and reversal | 0.13 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.05 |
| rank IC x 100 | -0.48 | -0.61 |
| IC t-stat | -4.86 | -4.63 |
| P&L t-stat, gross, unsmoothed | -0.62 | 0.18 |
| Sharpe, gross, best-net half-life | -0.18 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.14 |
| best-net half-life | 40 | 5 |
| style R² | 0.64 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.18 | **0.13** | -0.28 | -0.02 | 0.44 |
| unsmoothed (h0) | -0.21 | 0.18 | -0.32 | -0.04 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.15 | -0.08 | 0.05 | -0.07 | -0.61 | 0.04 | -0.57 | -0.03 | 0.44 | 0.44 | 0.29 | 0.38 | -0.39 | 0.64 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.21 | -1.03% | 0.37% | 2.9% |
| 2 | -0.48 | -0.20 | -0.95% | 0.31% | 2.4% |
| 5 | -0.47 | -0.20 | -0.92% | 0.29% | 2.3% |
| 10 | -0.46 | -0.19 | -0.90% | 0.27% | 2.2% |
| 20 | -0.45 | -0.18 | -0.87% | 0.26% | 2.1% |
| 40 | -0.44 | -0.18 | -0.86% | 0.25% | 2.0% |
| 60 | -0.46 | -0.20 | -0.88% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.48 | -0.47 | -0.47 | -0.47 | -0.46 | -0.46 | -0.46 | -0.45 | -0.46 | -0.46 | -0.45 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.71 | 0.35 | 0.65 | 0.21 | 0.71 | 0.35 |
| 2013 | -0.17 | 0.65 | 0.17 | 0.52 | -0.07 | 0.65 | 0.17 |
| 2014 | -0.67 | -1.21 | -1.60 | -1.55 | -2.02 | -1.21 | -1.60 |
| 2015 | -0.95 | -1.54 | -1.81 | -1.59 | -1.90 | -1.54 | -1.81 |
| 2016 | 0.24 | 2.05 | 1.80 | 2.25 | 1.92 | 2.05 | 1.80 |
| 2017 | -0.63 | -1.18 | -1.55 | -1.07 | -1.51 | -1.18 | -1.55 |
| 2018 | -0.47 | -0.98 | -1.28 | -0.79 | -1.15 | -0.98 | -1.28 |
| 2019 | -0.39 | 0.95 | 0.69 | 1.17 | 0.86 | 0.95 | 0.69 |
| 2020 | -0.93 | -1.18 | -1.38 | -1.05 | -1.27 | -1.18 | -1.38 |
| 2021 | -0.52 | 0.08 | -0.12 | -0.26 | -0.51 | 0.08 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.18

- Top 1% of name-days: -269% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.59% against -0.35%).
- Against the market: long side -0.05% a year (Sharpe -0.05), short side -0.31% (Sharpe -0.24; positive = its names lagged the market); long share 13%. Raw: long 7.81%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -177% | 0.63% | 0.59 | 0.33 |
| mid | 247% | -0.88% | -0.76 | 0.33 |
| high | 30% | -0.11% | -0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.046% | -12.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.043% | 12.1% | 985 |
| BOOT@2014-10-30 | BOOT | -0.042% | 11.9% | 1471 |
| BAS@2005-12-09 | BAS | 0.037% | -10.6% | 1383 |
| MHO@2004-01-02 | MHO | -0.037% | 10.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.037% | -10.4% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.035% | 10.0% | 2517 |
| SCST@2004-01-02 | SAIA | -0.035% | 9.9% | 2517 |
| IMMU@2004-01-02 |  | 0.032% | -9.1% | 926 |
| AMZN@2004-01-02 | AMZN | 0.032% | -9.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00142 | 295.4% | 0.4195% | -11.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00170 | 146.0% | -0.2477% | 7.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00109 | 145.0% | 0.1579% | -4.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1529% | -4.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00173 | -87.3% | 0.1515% | -4.3% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00143 | -82.8% | 0.1185% | -3.3% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00133 | 85.8% | 0.1142% | -3.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00130 | -86.4% | 0.1121% | -3.2% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00111 | 99.8% | 0.1105% | -3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00091 | 121.7% | 0.1101% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: -211% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.62% against -0.41%).
- Against the market: long side -0.13% a year (Sharpe -0.14), short side -0.28% (Sharpe -0.22; positive = its names lagged the market); long share 32%. Raw: long 7.73%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -160% | 0.66% | 0.65 | 0.33 |
| mid | 213% | -0.88% | -0.75 | 0.33 |
| high | 47% | -0.19% | -0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.043% | -10.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.042% | 10.2% | 985 |
| SCST@2004-01-02 | SAIA | -0.037% | 9.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.037% | -8.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.036% | 8.9% | 1471 |
| MHO@2004-01-02 | MHO | -0.035% | 8.5% | 2517 |
| BAS@2005-12-09 | BAS | 0.033% | -8.0% | 1383 |
| SIVB@2004-01-02 | SIVB | -0.033% | 8.0% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.029% | -7.1% | 2517 |
| IMMU@2004-01-02 |  | 0.029% | -7.1% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00134 | 295.4% | 0.3971% | -9.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00191 | 146.0% | -0.2795% | 6.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1478% | -3.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00162 | -87.3% | 0.1416% | -3.4% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1370% | -3.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00103 | 121.7% | 0.1255% | -3.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00140 | -82.8% | 0.1159% | -2.8% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00132 | -86.4% | 0.1138% | -2.8% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00132 | -84.5% | 0.1113% | -2.7% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00121 | -85.4% | 0.1033% | -2.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.52 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **63,639**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
