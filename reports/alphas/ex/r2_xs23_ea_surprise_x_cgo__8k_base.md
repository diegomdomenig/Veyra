# r2_xs23_ea_surprise_x_cgo__8k_base

Hard non-earnings 8-Ks (XS11's f8H, no 2.02 nearby): reaction z0 = the industry-adjusted return of the filing session over sigma63, clipped +-3; z0 alone (the base of variant c); decayed over 60 sessions from the next session, truncated at 50 sessions after the filing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.48 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.37 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 17% / 42% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.45 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.17 |
| residual Sharpe after momentum and reversal | 0.48 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.34 |
| rank IC x 100 | 0.08 | 0.05 |
| IC t-stat | 1.68 | 1.02 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.49 |
| Sharpe, gross, best-net half-life | 0.47 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.49 | **0.48** | 0.10 | -0.04 | 0.12 |
| unsmoothed (h0) | 0.30 | 0.55 | 0.04 | -0.16 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.18 | -0.04 | 0.07 | -0.03 | -0.10 | 0.38 | 0.03 | 0.10 | 0.22 | -0.10 | -0.13 | -0.07 | -0.10 | 0.10 | 0.21 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.30 | -1.23% | 1.51% | 12.0% |
| 2 | -0.33 | 0.45 | -0.56% | 1.08% | 8.6% |
| 5 | -0.22 | 0.47 | -0.37% | 0.89% | 7.0% |
| 10 | -0.15 | 0.48 | -0.23% | 0.73% | 5.8% |
| 20 | -0.08 | 0.49 | -0.12% | 0.58% | 4.6% |
| 40 | -0.06 | 0.46 | -0.08% | 0.46% | 3.7% |
| 60 | -0.02 | 0.47 | -0.02% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.09 | 0.08 | 0.08 | 0.11 | 0.11 | 0.10 | 0.09 | 0.08 | 0.09 | 0.08 | 0.07 | 0.07 | 0.09 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.80 | -1.45 | -0.84 | -2.02 | 0.07 | -0.47 |
| 2013 | -0.07 | 0.23 | -0.48 | -0.28 | -1.70 | 0.37 | -0.22 |
| 2014 | 0.03 | 1.33 | 0.65 | 1.66 | 0.43 | 0.87 | 0.31 |
| 2015 | 0.38 | 2.21 | 1.69 | 2.79 | 1.77 | 1.56 | 1.11 |
| 2016 | 0.20 | -0.34 | -0.90 | 0.97 | -0.08 | -0.82 | -1.35 |
| 2017 | 0.20 | 1.82 | 1.20 | 0.15 | -0.91 | 2.15 | 1.64 |
| 2018 | 0.08 | 1.83 | 1.17 | 0.16 | -0.89 | 1.82 | 1.29 |
| 2019 | 0.03 | -0.68 | -1.26 | -0.66 | -1.80 | -1.17 | -1.66 |
| 2020 | 0.05 | -0.33 | -0.78 | -0.16 | -0.79 | -0.63 | -1.06 |
| 2021 | -0.04 | 0.18 | -0.33 | -0.42 | -1.30 | 0.90 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.49

- Top 1% of name-days: 62% of the gross P&L (17% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.52% against 0.72%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side 0.78% (Sharpe 0.69; positive = its names lagged the market); long share -4%. Raw: long 7.80%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.28% | 0.31 | 0.31 |
| mid | 63% | 0.45% | 0.51 | 0.33 |
| high | -3% | -0.02% | -0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.075% | 10.5% | 2283 |
| WLL@2004-01-02 | WLL | -0.063% | -8.8% | 1971 |
| KPTI@2013-11-06 | KPTI | 0.054% | 7.5% | 1699 |
| CDIS@2004-01-02 | HLX | 0.052% | 7.3% | 1968 |
| BCEI@2011-12-15 |  | 0.050% | 7.0% | 1539 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 6.3% | 2331 |
| TDSC@2004-01-02 | DDD | 0.044% | 6.1% | 2434 |
| ESV@2004-01-02 |  | 0.044% | 6.1% | 1658 |
| ZAGG@2009-11-10 | ZAGG | -0.041% | -5.7% | 972 |
| STRP@2013-08-01 |  | 0.041% | 5.7% | 426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 230.9% | -0.3178% | -4.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00368 | 74.6% | -0.2745% | -3.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00223 | 121.7% | 0.2710% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2513% | 3.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00328 | -75.9% | 0.2486% | 3.5% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00344 | -71.8% | 0.2469% | 3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00157 | 151.2% | 0.2372% | 3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00083 | 281.1% | 0.2323% | 3.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00325 | -68.0% | 0.2207% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00182 | 120.1% | -0.2190% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 61% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.37% against 0.53%).
- Against the market: long side -0.39% a year (Sharpe -0.34), short side 0.92% (Sharpe 0.65; positive = its names lagged the market); long share -76%. Raw: long 7.45%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.36% | 0.33 | 0.30 |
| mid | 35% | 0.19% | 0.18 | 0.33 |
| high | -3% | -0.01% | -0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.073% | 13.7% | 1330 |
| BCEI@2011-12-15 |  | 0.060% | 11.2% | 1145 |
| TDSC@2004-01-02 | DDD | 0.059% | 11.1% | 1373 |
| RETA@2016-05-26 | RETA | 0.059% | 11.0% | 547 |
| RVNC@2014-02-06 | RVNC | -0.057% | -10.7% | 1174 |
| ERI@2014-09-22 | CZR | -0.056% | -10.4% | 873 |
| OAS@2010-06-17 | OAS | -0.052% | -9.7% | 1264 |
| VVUS@2004-01-02 | VVUS | 0.052% | 9.6% | 547 |
| ZGNX@2010-11-23 | ZGNX | -0.051% | -9.5% | 873 |
| TMSTw@2014-06-19 | TMST | -0.051% | -9.5% | 460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00377 | 172.2% | -0.6491% | -12.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00447 | 77.5% | 0.3465% | 6.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00361 | 87.7% | -0.3171% | -5.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00438 | -68.8% | -0.3012% | -5.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00472 | 57.0% | 0.2689% | 5.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00478 | -55.0% | 0.2630% | 4.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00352 | 74.3% | 0.2619% | 4.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00341 | -75.9% | 0.2586% | 4.8% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00420 | -57.8% | -0.2424% | -4.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00414 | 55.7% | 0.2303% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.12 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **60,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
