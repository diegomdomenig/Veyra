# r2_fc63_asset_growth_by_funding__ms

The main neutralised to market + style instead of industry (funding mix differs by industry).

Family FU-C, catalogue idea FC63; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1175% / 16% / -299% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.85.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.02 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | -0.02 |
| residual Sharpe after momentum and reversal | 0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.10 |
| rank IC x 100 | 0.32 | 0.41 |
| IC t-stat | 3.38 | 3.58 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.05 |
| Sharpe, gross, best-net half-life | -0.05 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.05 | **0.09** | -0.10 | -0.04 | 0.04 |
| unsmoothed (h0) | -0.09 | -0.02 | -0.06 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.37 | 0.02 | 0.04 | -0.18 | -0.17 | 0.07 | -0.17 | 0.14 | 0.15 | 0.15 | 0.55 | 0.14 | -0.23 | 0.37 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.09 | -0.92% | 0.41% | 3.3% |
| 2 | -0.36 | -0.15 | -1.05% | 0.37% | 2.9% |
| 5 | -0.37 | -0.17 | -1.10% | 0.35% | 2.8% |
| 10 | -0.38 | -0.18 | -1.11% | 0.34% | 2.7% |
| 20 | -0.36 | -0.16 | -1.04% | 0.32% | 2.5% |
| 40 | -0.29 | -0.10 | -0.84% | 0.30% | 2.3% |
| 60 | -0.23 | -0.05 | -0.68% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.29 | 0.29 | 0.28 | 0.28 | 0.27 | 0.27 | 0.25 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 | 0.24 | 0.24 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -0.26 | -0.52 | -0.06 | -0.41 | -0.26 | -0.52 |
| 2013 | 0.13 | -0.24 | -0.50 | -0.49 | -0.82 | -0.24 | -0.50 |
| 2014 | 0.18 | -0.44 | -0.65 | -0.59 | -0.84 | -0.44 | -0.65 |
| 2015 | 0.31 | -0.02 | -0.20 | 0.23 | 0.01 | -0.02 | -0.20 |
| 2016 | 0.31 | 0.55 | 0.36 | 0.64 | 0.40 | 0.55 | 0.36 |
| 2017 | 0.56 | -0.69 | -0.91 | -0.17 | -0.44 | -0.69 | -0.91 |
| 2018 | 0.27 | -0.33 | -0.53 | -0.22 | -0.46 | -0.33 | -0.53 |
| 2019 | -0.30 | -1.45 | -1.64 | -1.87 | -2.13 | -1.45 | -1.64 |
| 2020 | -0.05 | -0.75 | -0.90 | -0.95 | -1.11 | -0.75 | -0.90 |
| 2021 | 1.30 | 2.35 | 2.20 | 1.94 | 1.76 | 2.35 | 2.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.05

- Top 1% of name-days: 1175% of the gross P&L (16% of the absolute contributions); top 10 names: -299%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.19% against -0.14%).
- Against the market: long side 0.14% a year (Sharpe 0.08), short side -0.29% (Sharpe -0.10; positive = its names lagged the market); long share -92%. Raw: long 8.02%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -426% | 0.60% | 0.46 | 0.30 |
| mid | 552% | -0.78% | -0.48 | 0.36 |
| high | -26% | 0.04% | 0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | 0.087% | -62.2% | 1421 |
| ALGN@2004-01-02 | ALGN | 0.076% | -53.7% | 2517 |
| TTD@2016-09-21 | TTD | 0.071% | -50.3% | 1039 |
| AMD@2004-01-02 | AMD | 0.065% | -46.0% | 1450 |
| TWP@2004-01-02 | TREX | 0.065% | -46.0% | 2372 |
| EPAM@2012-02-08 | EPAM | 0.062% | -43.8% | 2098 |
| TSLA@2010-06-29 | TSLA | -0.062% | 43.8% | 2478 |
| ODFL@2004-01-02 | ODFL | 0.059% | -42.0% | 2517 |
| ADPT@2014-06-25 | ADPT | -0.058% | 41.1% | 420 |
| LULU@2007-07-30 | LULU | 0.056% | -39.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00199 | 281.1% | -0.5583% | 39.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3185% | 22.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00138 | 171.6% | -0.2370% | 16.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00220 | 91.1% | 0.2004% | -14.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00234 | -81.2% | 0.1900% | -13.5% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00178 | 106.0% | -0.1884% | 13.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00164 | 112.2% | -0.1844% | 13.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00182 | 101.1% | -0.1839% | 13.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00119 | 145.0% | -0.1728% | 12.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00138 | 121.7% | -0.1676% | 11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 905% of the gross P&L (12% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.12% against -0.26%).
- Against the market: long side 0.09% a year (Sharpe 0.04), short side -0.36% (Sharpe -0.12; positive = its names lagged the market); long share -31%. Raw: long 7.96%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -230% | 0.59% | 0.43 | 0.29 |
| mid | 243% | -0.63% | -0.40 | 0.36 |
| high | 86% | -0.22% | -0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.082% | -31.9% | 1199 |
| TSLA@2010-06-29 | TSLA | -0.077% | 30.0% | 2238 |
| SEDG@2015-03-26 | SEDG | 0.076% | -29.5% | 1421 |
| ACAD@2004-05-27 | ACAD | -0.068% | 26.4% | 1287 |
| TTD@2016-09-21 | TTD | 0.066% | -25.6% | 1039 |
| ALGN@2004-01-02 | ALGN | 0.065% | -25.2% | 2373 |
| ADPT@2014-06-25 | ADPT | -0.063% | 24.3% | 420 |
| FLGT@2016-09-29 | FLGT | 0.060% | -23.2% | 442 |
| HTI@2004-11-01 | HALO | -0.057% | 22.1% | 1538 |
| TWP@2004-01-02 | TREX | 0.057% | -22.0% | 1822 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00190 | 281.1% | -0.5348% | 20.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00148 | 295.4% | -0.4375% | 17.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00195 | 171.6% | -0.3347% | 13.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00176 | 146.0% | 0.2568% | -10.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00273 | 91.1% | 0.2485% | -9.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00204 | 114.4% | -0.2332% | 9.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00175 | 130.0% | -0.2272% | 8.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00284 | -68.0% | -0.1930% | 7.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00180 | 106.0% | -0.1910% | 7.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00186 | 101.1% | -0.1882% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.29 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **88,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
