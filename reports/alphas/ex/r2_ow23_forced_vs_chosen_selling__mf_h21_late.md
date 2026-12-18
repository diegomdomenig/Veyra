# r2_ow23_forced_vs_chosen_selling__mf_h21_late

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions from the 6th session after disclosure.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 17% / -24% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | 0.14 |
| residual Sharpe after momentum and reversal | 0.55 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.59 |
| rank IC x 100 | -0.06 | -0.10 |
| IC t-stat | -0.38 | -0.90 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.45 |
| Sharpe, gross, best-net half-life | 0.53 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.55** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.09 | 0.08 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.09 | -0.01 | 0.03 | -0.03 | 0.05 | 0.07 | -0.05 | 0.05 | 0.04 | 0.02 | 0.03 | 0.05 | -0.03 | 0.03 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | 0.09 | -2.50% | 2.49% | 19.7% |
| 2 | -0.87 | 0.13 | -1.63% | 1.67% | 13.2% |
| 5 | -0.69 | 0.19 | -1.25% | 1.36% | 10.8% |
| 10 | -0.24 | 0.41 | -0.40% | 0.82% | 6.5% |
| 20 | -0.05 | 0.50 | -0.08% | 0.58% | 4.6% |
| 40 | 0.02 | 0.51 | 0.03% | 0.45% | 3.5% |
| 60 | 0.07 | 0.53 | 0.10% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.00 | -0.02 | -0.06 | -0.02 | -0.04 | -0.11 | -0.10 | -0.06 | -0.11 | 0.00 | -0.01 | -0.07 | -0.05 | 0.06 | -0.02 | 0.03 | -0.04 | 0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.09 | -0.62 | -0.59 | -1.98 | -0.09 | -0.62 |
| 2013 | -0.18 | 0.25 | -0.26 | 0.65 | -1.24 | 0.25 | -0.26 |
| 2014 | -0.50 | 0.50 | -0.04 | 0.14 | -1.49 | 0.50 | -0.04 |
| 2015 | 0.01 | 1.02 | 0.50 | -0.05 | -1.61 | 1.02 | 0.50 |
| 2016 | 0.81 | -0.57 | -1.08 | 1.20 | -0.42 | -0.57 | -1.08 |
| 2017 | 0.56 | 1.88 | 1.32 | -0.61 | -2.16 | 1.88 | 1.32 |
| 2018 | 0.22 | 0.14 | -0.37 | 0.54 | -0.98 | 0.14 | -0.37 |
| 2019 | -0.31 | 0.79 | 0.33 | 0.72 | -0.74 | 0.79 | 0.33 |
| 2020 | -0.49 | -0.12 | -0.56 | -1.34 | -2.21 | -0.12 | -0.56 |
| 2021 | -0.61 | 1.36 | 1.06 | 1.03 | -0.11 | 1.36 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 4% of the gross P&L (17% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.73% against 0.74%).
- Against the market: long side 0.45% a year (Sharpe 0.48), short side 0.30% (Sharpe 0.25; positive = its names lagged the market); long share 60%. Raw: long 8.31%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.43% | 0.44 | 0.33 |
| mid | 26% | 0.19% | 0.15 | 0.36 |
| high | 16% | 0.12% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | -0.052% | -7.0% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.046% | 6.1% | 432 |
| MANH@2004-01-02 | MANH | -0.044% | -6.0% | 2517 |
| BE@2018-07-25 | BE | -0.043% | -5.7% | 547 |
| TTD@2016-09-21 | TTD | -0.043% | -5.7% | 1055 |
| SGH@2017-05-24 | SGH | -0.042% | -5.7% | 903 |
| CVETV@2019-02-05 | CVET | -0.042% | -5.6% | 483 |
| CWEI@2004-01-02 |  | 0.041% | 5.5% | 1340 |
| CTB@2004-01-02 |  | 0.040% | 5.4% | 2390 |
| CONN@2004-01-02 | CONN | -0.040% | -5.3% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00156 | 193.5% | 0.3014% | 4.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00239 | 95.9% | -0.2293% | -3.1% |  |
| 2012-05-09 | CPWM@2004-01-02 | CPWM | -0.00998 | 21.9% | -0.2185% | -2.9% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00293 | -68.8% | -0.2018% | -2.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00403 | 46.3% | -0.1870% | -2.5% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | -0.00573 | 32.5% | -0.1862% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1854% | -2.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00268 | 65.0% | -0.1742% | -2.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00175 | 96.0% | -0.1684% | -2.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00266 | -61.8% | 0.1647% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 269% of the gross P&L (28% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.20% against 0.18%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side 0.19% (Sharpe 0.10; positive = its names lagged the market); long share -15%. Raw: long 4.63%, short -4.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 0.24% | 0.19 | 0.23 |
| mid | 391% | 0.71% | 0.47 | 0.26 |
| high | -422% | -0.76% | -0.61 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ILMN@2004-01-02 | ILMN | -0.087% | -48.2% | 1965 |
| TRGP@2010-12-07 | TRGP | -0.074% | -40.7% | 1965 |
| PE@2014-05-23 |  | -0.068% | -37.4% | 1104 |
| AIMT@2015-08-06 |  | -0.064% | -35.5% | 734 |
| OII@2004-01-02 | OII | 0.064% | 35.2% | 1619 |
| UPWK@2018-10-03 | UPWK | 0.062% | 34.4% | 448 |
| NOI@2004-01-02 | NOV | 0.060% | 33.3% | 1965 |
| IPXL@2004-01-02 |  | 0.056% | 31.1% | 1264 |
| RTRX@2014-01-10 | TVTX | 0.056% | 31.0% | 1307 |
| EOG@2004-01-02 | EOG | -0.054% | -30.0% | 1965 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01595 | 46.3% | -0.7394% | -40.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00407 | 171.6% | -0.6979% | -38.6% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01269 | 42.6% | -0.5408% | -29.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00344 | 145.0% | 0.4981% | 27.5% |  |
| 2017-08-03 | STMP@2004-01-02 | STMP | -0.01199 | 35.9% | -0.4301% | -23.8% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00870 | 43.6% | 0.3792% | 21.0% |  |
| 2016-06-29 | CLVS@2011-11-16 | CLVS | -0.01663 | 21.9% | -0.3641% | -20.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00403 | 83.4% | -0.3359% | -18.6% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00601 | -55.8% | 0.3352% | 18.5% |  |
| 2016-02-05 | LGF@2004-01-02 | LGF | -0.01219 | -27.2% | 0.3315% | 18.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.10 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **27,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
