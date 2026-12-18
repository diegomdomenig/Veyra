# r2_in27_stake_depletion__tail50

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -1 where DEP >= 0.5, else 0 (carried); W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.09 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.31 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 674% / 28% / 211% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0052 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.03 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | -0.18 | 0.01 |
| residual Sharpe after momentum and reversal | 0.09 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.09 |
| rank IC x 100 | 0.19 | 0.13 |
| IC t-stat | 0.92 | 0.77 |
| P&L t-stat, gross, unsmoothed | -0.57 | 0.05 |
| Sharpe, gross, best-net half-life | -0.16 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.14 |
| best-net half-life | 60 | 5 |
| style R² | 0.40 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.15 | **0.09** | -0.30 | -0.02 | 0.27 |
| unsmoothed (h0) | -0.18 | 0.06 | -0.30 | -0.03 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.22 | -0.05 | 0.08 | -0.14 | -0.47 | 0.03 | -0.45 | 0.02 | 0.34 | 0.32 | 0.29 | 0.28 | -0.31 | 0.40 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.18 | -1.24% | 0.52% | 4.1% |
| 2 | -0.41 | -0.16 | -1.05% | 0.40% | 3.2% |
| 5 | -0.38 | -0.15 | -0.99% | 0.36% | 2.8% |
| 10 | -0.38 | -0.16 | -0.98% | 0.33% | 2.6% |
| 20 | -0.39 | -0.17 | -0.98% | 0.31% | 2.4% |
| 40 | -0.40 | -0.17 | -0.97% | 0.29% | 2.3% |
| 60 | -0.38 | -0.16 | -0.91% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.20 | 0.20 | 0.22 | 0.22 | 0.23 | 0.25 | 0.25 | 0.24 | 0.24 | 0.25 | 0.26 | 0.24 | 0.24 | 0.24 | 0.26 | 0.26 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.17 | 0.85 | 1.27 | 0.86 | 1.21 | 0.91 |
| 2013 | 0.46 | 0.91 | 0.50 | 0.86 | 0.35 | 0.70 | 0.31 |
| 2014 | 0.30 | -0.17 | -0.47 | -0.14 | -0.52 | -0.17 | -0.48 |
| 2015 | 0.09 | -0.61 | -0.85 | -0.69 | -1.00 | -0.37 | -0.62 |
| 2016 | -0.29 | 1.87 | 1.62 | 1.54 | 1.23 | 1.97 | 1.75 |
| 2017 | 0.11 | -1.17 | -1.47 | -1.17 | -1.55 | -1.37 | -1.64 |
| 2018 | 0.71 | -0.29 | -0.52 | -0.33 | -0.62 | -0.44 | -0.65 |
| 2019 | 0.12 | 0.22 | -0.00 | 0.40 | 0.12 | -0.22 | -0.42 |
| 2020 | 1.07 | -2.00 | -2.18 | -2.04 | -2.26 | -1.98 | -2.16 |
| 2021 | -1.09 | 0.15 | -0.04 | 0.04 | -0.20 | 0.33 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.15

- Top 1% of name-days: 674% of the gross P&L (28% of the absolute contributions); top 10 names: 211%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.78% against -0.38%).
- Against the market: long side 0.31% a year (Sharpe 0.16), short side -0.71% (Sharpe -0.19; positive = its names lagged the market); long share -75%. Raw: long 8.17%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -122% | 0.46% | 0.37 | 0.24 |
| mid | 211% | -0.80% | -0.53 | 0.34 |
| high | 11% | -0.04% | -0.02 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.204% | 53.8% | 1070 |
| BOOT@2014-10-30 | BOOT | -0.138% | 36.3% | 1471 |
| CDLX@2018-02-09 | CDLX | -0.136% | 35.8% | 588 |
| ROKU@2017-09-28 | ROKU | -0.133% | 35.1% | 819 |
| GPRO@2014-06-26 | GPRO | 0.121% | -32.0% | 1244 |
| COUP@2016-10-06 | COUP | -0.107% | 28.2% | 1070 |
| GPAC@2015-10-29 | PRPL | -0.100% | 26.5% | 442 |
| MHO@2004-01-02 | MHO | -0.099% | 26.2% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.098% | 25.9% | 442 |
| TTPH@2013-03-20 | TTPH | 0.095% | -24.9% | 332 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00719 | -86.4% | 0.6206% | -16.4% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00723 | -71.8% | 0.5192% | -13.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00586 | -82.8% | 0.4854% | -12.8% | yes |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00812 | 57.2% | -0.4649% | 12.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00511 | -87.3% | 0.4465% | -11.8% | yes |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00730 | 56.9% | -0.4157% | 11.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00425 | -92.8% | 0.3939% | -10.4% | yes |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00541 | -68.8% | 0.3719% | -9.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00434 | -85.4% | 0.3701% | -9.8% | yes |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00547 | 67.1% | -0.3669% | 9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 547% of the gross P&L (28% of the absolute contributions); top 10 names: 166%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.86% against -0.48%).
- Against the market: long side 0.26% a year (Sharpe 0.13), short side -0.77% (Sharpe -0.20; positive = its names lagged the market); long share -50%. Raw: long 8.13%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -101% | 0.48% | 0.38 | 0.24 |
| mid | 174% | -0.83% | -0.54 | 0.34 |
| high | 28% | -0.13% | -0.08 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.192% | 40.2% | 1070 |
| ROKU@2017-09-28 | ROKU | -0.136% | 28.5% | 819 |
| CDLX@2018-02-09 | CDLX | -0.136% | 28.4% | 588 |
| BOOT@2014-10-30 | BOOT | -0.131% | 27.5% | 1471 |
| GPRO@2014-06-26 | GPRO | 0.114% | -23.9% | 1244 |
| COUP@2016-10-06 | COUP | -0.113% | 23.7% | 1070 |
| MHO@2004-01-02 | MHO | -0.102% | 21.3% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.097% | 20.3% | 442 |
| CARG@2017-10-12 | CARG | 0.095% | -19.8% | 819 |
| VEEV@2013-10-16 | VEEV | -0.095% | 19.8% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00702 | -86.4% | 0.6066% | -12.7% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00678 | -71.8% | 0.4870% | -10.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00575 | -82.8% | 0.4761% | -10.0% | yes |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00687 | 69.2% | -0.4753% | 10.0% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00819 | 57.2% | -0.4686% | 9.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00502 | -87.3% | 0.4380% | -9.2% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00434 | -92.8% | 0.4027% | -8.4% | yes |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00576 | 67.1% | -0.3863% | 8.1% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00674 | 56.9% | -0.3837% | 8.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00447 | -85.4% | 0.3813% | -8.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.09 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **65,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
