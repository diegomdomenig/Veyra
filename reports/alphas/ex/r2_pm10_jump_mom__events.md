# r2_pm10_jump_mom__events

Only stocks with a jump in the window hold a position.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 14% / 69% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.28 |
| residual Sharpe after momentum and reversal | 0.01 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.04 |
| rank IC x 100 | -0.11 | -0.06 |
| IC t-stat | -0.95 | -0.42 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.83 |
| Sharpe, gross, best-net half-life | 0.25 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.01** | 0.39 | -0.04 | 0.60 |
| unsmoothed (h0) | -0.22 | -0.09 | 0.22 | -0.25 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.22 | -0.01 | -0.01 | -0.00 | 0.74 | 0.04 | 0.21 | 0.16 | -0.28 | -0.31 | -0.33 | -0.31 | 0.16 | 0.64 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.22 | -1.81% | 1.02% | 8.1% |
| 2 | -0.79 | -0.33 | -1.79% | 0.79% | 6.2% |
| 5 | -0.66 | -0.23 | -1.44% | 0.68% | 5.4% |
| 10 | -0.54 | -0.14 | -1.15% | 0.60% | 4.8% |
| 20 | -0.27 | 0.08 | -0.58% | 0.51% | 4.1% |
| 40 | -0.15 | 0.15 | -0.32% | 0.40% | 3.2% |
| 60 | -0.02 | 0.25 | -0.05% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.11 | -0.11 | -0.13 | -0.13 | -0.10 | -0.08 | -0.11 | -0.09 | -0.07 | -0.06 | -0.05 | -0.06 | -0.06 | -0.05 | -0.05 | -0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.44 | 0.14 | -0.25 | -0.87 | 0.44 | 0.14 |
| 2013 | 0.19 | 1.34 | 0.98 | 1.20 | 0.42 | 1.34 | 0.98 |
| 2014 | -0.02 | 0.62 | 0.30 | 0.57 | -0.01 | 0.62 | 0.30 |
| 2015 | 0.29 | 0.28 | 0.07 | 0.45 | -0.13 | 0.28 | 0.07 |
| 2016 | -0.59 | -2.31 | -2.63 | -1.16 | -1.84 | -2.31 | -2.63 |
| 2017 | 0.05 | 0.59 | 0.32 | 0.79 | 0.10 | 0.59 | 0.32 |
| 2018 | 0.09 | 0.68 | 0.42 | 0.29 | -0.41 | 0.68 | 0.42 |
| 2019 | -0.65 | -0.52 | -0.80 | -1.39 | -2.07 | -0.52 | -0.80 |
| 2020 | -0.40 | -0.03 | -0.24 | -1.18 | -1.53 | -0.03 | -0.24 |
| 2021 | -0.00 | 1.59 | 1.30 | -0.16 | -0.70 | 1.59 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: 17% of the gross P&L (14% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.32% against 0.57%).
- Against the market: long side 0.38% a year (Sharpe 0.27), short side 0.24% (Sharpe 0.20; positive = its names lagged the market); long share 61%. Raw: long 8.20%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.16% | 0.19 | 0.34 |
| mid | 32% | 0.18% | 0.16 | 0.34 |
| high | 39% | 0.22% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.099% | 17.5% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.053% | 9.3% | 1911 |
| BLNK@2018-02-14 | BLNK | 0.046% | 8.2% | 276 |
| INHX@2004-06-04 |  | 0.044% | 7.7% | 40 |
| AVII@2004-01-02 | SRPT | 0.043% | 7.6% | 2328 |
| OMI@2004-01-02 | OMI | 0.037% | 6.6% | 2344 |
| PLUG@2004-01-02 | PLUG | 0.037% | 6.5% | 442 |
| DFNS@2020-03-23 | IRNT | -0.033% | -5.9% | 42 |
| NVAX@2004-01-02 | NVAX | 0.033% | 5.8% | 985 |
| ACAD@2004-05-27 | ACAD | 0.032% | 5.7% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00269 | 199.7% | 0.5364% | 9.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00296 | 140.1% | 0.4151% | 7.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00210 | 145.0% | 0.3049% | 5.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00248 | 85.8% | 0.2128% | 3.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00228 | 87.3% | 0.1988% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00146 | 134.8% | 0.1966% | 3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00188 | 103.9% | 0.1949% | 3.4% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00284 | 61.9% | 0.1759% | 3.1% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.00258 | 67.1% | -0.1733% | -3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1639% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.73% against -0.53%).
- Against the market: long side -0.19% a year (Sharpe -0.14), short side -0.33% (Sharpe -0.22; positive = its names lagged the market); long share 36%. Raw: long 7.67%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | 0.11% | 0.12 | 0.33 |
| mid | 38% | -0.20% | -0.18 | 0.34 |
| high | 83% | -0.44% | -0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.086% | -16.1% | 1827 |
| FLGT@2016-09-29 | FLGT | -0.069% | 12.9% | 253 |
| CD@2004-01-02 | CAR | -0.047% | 8.7% | 1917 |
| INHX@2004-06-04 |  | 0.045% | -8.4% | 40 |
| IRTC@2016-10-20 | IRTC | 0.044% | -8.3% | 750 |
| APA@2004-01-02 | APA | -0.043% | 8.1% | 1546 |
| VSTO@2015-02-10 | VSTO | -0.038% | 7.1% | 1070 |
| SYNA@2004-01-02 | SYNA | 0.035% | -6.5% | 2063 |
| PTLA@2013-05-22 |  | 0.033% | -6.3% | 1149 |
| PTCT@2013-06-20 | PTCT | -0.032% | 6.1% | 1315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00303 | 140.1% | 0.4244% | -8.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00212 | 199.7% | 0.4236% | -8.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00311 | 103.9% | 0.3228% | -6.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00140 | 170.8% | -0.2391% | 4.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00278 | 85.8% | 0.2390% | -4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2097% | 3.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00215 | -92.8% | 0.1997% | -3.8% | yes |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00278 | -60.0% | -0.1670% | 3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00123 | 134.8% | 0.1654% | -3.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00309 | 52.7% | 0.1627% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.07 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **6,358**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
