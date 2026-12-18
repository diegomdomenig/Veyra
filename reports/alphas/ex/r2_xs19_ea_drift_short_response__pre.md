# r2_xs19_ea_drift_short_response__pre

Catalogue (c): as main with AS over the pre-release trade dates a-5 .. a-1 (anticipation, not reading); entry at a+3.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -160% / 15% / 0% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.25 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.05 | 0.03 |
| residual Sharpe after momentum and reversal | -0.01 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.31 |
| rank IC x 100 | 0.22 | 0.31 |
| IC t-stat | 3.13 | 3.74 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.08 |
| Sharpe, gross, best-net half-life | 0.35 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **-0.01** | 0.49 | 0.06 | 0.61 |
| unsmoothed (h0) | 0.05 | -0.30 | 0.44 | 0.06 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.18 | 0.17 | 0.04 | -0.03 | 0.06 | 0.69 | -0.10 | 0.45 | 0.12 | -0.43 | -0.41 | -0.24 | -0.29 | 0.52 | 0.72 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.05 | -2.90% | 2.80% | 22.3% |
| 2 | -0.46 | 0.18 | -1.45% | 1.77% | 14.1% |
| 5 | -0.21 | 0.29 | -0.59% | 1.18% | 9.3% |
| 10 | -0.06 | 0.31 | -0.16% | 0.77% | 6.1% |
| 20 | 0.04 | 0.33 | 0.12% | 0.53% | 4.2% |
| 40 | 0.11 | 0.34 | 0.31% | 0.41% | 3.2% |
| 60 | 0.14 | 0.35 | 0.39% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.23 | 0.24 | 0.25 | 0.28 | 0.28 | 0.27 | 0.28 | 0.28 | 0.29 | 0.27 | 0.25 | 0.26 | 0.25 | 0.26 | 0.26 | 0.24 | 0.23 | 0.25 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.63 | 0.32 | 0.35 | -1.00 | 0.63 | 0.32 |
| 2013 | 0.02 | -1.58 | -2.01 | -1.06 | -2.73 | -1.58 | -2.01 |
| 2014 | 0.24 | 1.26 | 0.81 | 0.09 | -1.42 | 1.26 | 0.81 |
| 2015 | 0.61 | 1.59 | 1.36 | 0.85 | -0.16 | 1.59 | 1.36 |
| 2016 | 0.14 | -1.60 | -1.82 | -2.11 | -3.17 | -1.60 | -1.82 |
| 2017 | 0.54 | 1.03 | 0.75 | 1.54 | 0.54 | 1.03 | 0.75 |
| 2018 | 0.28 | 1.39 | 1.10 | 1.29 | 0.02 | 1.39 | 1.10 |
| 2019 | 0.01 | -0.69 | -0.92 | -1.17 | -2.19 | -0.69 | -0.92 |
| 2020 | -0.07 | 0.60 | 0.47 | -0.04 | -0.58 | 0.60 | 0.47 |
| 2021 | 0.52 | 0.93 | 0.73 | 0.45 | -0.28 | 0.93 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -160% of the gross P&L (15% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.13% against 1.00%).
- Against the market: long side 1.05% a year (Sharpe 0.55), short side -0.06% (Sharpe -0.04; positive = its names lagged the market); long share 106%. Raw: long 8.92%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.10% | 0.10 | 0.30 |
| mid | 58% | 0.58% | 0.43 | 0.34 |
| high | 32% | 0.32% | 0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.080% | -8.1% | 916 |
| DXCM@2005-04-14 | DXCM | 0.068% | 6.8% | 2429 |
| SGMS@2004-01-02 | SGMS | -0.061% | -6.1% | 2517 |
| EPAM@2012-02-08 | EPAM | 0.058% | 5.8% | 2047 |
| Z@2011-07-20 | Z | 0.057% | 5.7% | 2362 |
| FTNT@2009-11-18 | FTNT | 0.057% | 5.7% | 2371 |
| STRP@2013-08-01 |  | -0.052% | -5.3% | 555 |
| TRUP@2014-07-18 | TRUP | 0.051% | 5.1% | 921 |
| IPOA@2017-09-29 | SPCE | -0.049% | -4.9% | 534 |
| GME@2004-01-02 | GME | -0.048% | -4.9% | 2256 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2571% | -2.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00277 | -84.5% | 0.2342% | 2.3% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00075 | 295.4% | -0.2221% | -2.2% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00304 | -69.4% | -0.2107% | -2.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00305 | 62.5% | -0.1909% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00200 | -92.8% | 0.1858% | 1.9% | yes |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00374 | 47.1% | -0.1765% | -1.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00247 | -69.6% | 0.1718% | 1.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00183 | 87.7% | -0.1610% | -1.6% |  |
| 2017-06-19 | CLVS@2011-11-16 | CLVS | 0.00338 | 46.5% | 0.1573% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -631% of the gross P&L (23% of the absolute contributions); top 10 names: -70%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.39% against 0.15%).
- Against the market: long side 0.70% a year (Sharpe 0.26), short side -0.57% (Sharpe -0.22; positive = its names lagged the market); long share 565%. Raw: long 8.58%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | 0.21% | 0.13 | 0.30 |
| mid | -119% | -0.18% | -0.10 | 0.32 |
| high | 84% | 0.13% | 0.07 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.191% | -124.5% | 200 |
| GME@2004-01-02 | GME | -0.167% | -108.9% | 976 |
| ADBE@2004-01-02 | ADBE | 0.125% | 81.3% | 1201 |
| FRED@2004-01-02 | FRED | 0.115% | 74.9% | 420 |
| FDS@2004-01-02 | FDS | 0.114% | 74.4% | 925 |
| ZS@2018-03-16 | ZS | -0.102% | -66.6% | 318 |
| SAFM@2004-01-02 | SAFM | -0.099% | -64.6% | 1173 |
| RHAT@2004-01-02 |  | 0.096% | 62.7% | 921 |
| JOYG@2004-01-02 |  | 0.094% | 61.1% | 652 |
| APPY@2007-08-28 | RIOT | -0.091% | -59.4% | 167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00864 | 151.2% | -1.3058% | -85.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01271 | 72.5% | -0.9220% | -60.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00716 | 92.7% | -0.6635% | -43.3% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04636 | 14.1% | -0.6517% | -42.6% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02300 | 27.8% | -0.6389% | -41.7% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.02401 | -24.1% | 0.5778% | 37.7% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.02649 | 21.6% | -0.5716% | -37.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00505 | 112.2% | -0.5661% | -37.0% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02673 | 20.1% | 0.5359% | 35.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00397 | 134.8% | -0.5354% | -35.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.22 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **34,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
