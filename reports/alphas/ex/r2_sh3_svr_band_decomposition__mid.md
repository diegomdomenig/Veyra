# r2_sh3_svr_band_decomposition__mid

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the mid band -(E10 - E42).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.74 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 14% / -11% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.63 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.59 |
| residual Sharpe after momentum and reversal | 0.74 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.77 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.15 | 0.31 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.88 |
| Sharpe, gross, best-net half-life | 0.84 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.84 | **0.74** | 0.03 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.72 | 0.59 | 0.02 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.18 | -0.00 | -0.01 | 0.01 | 0.07 | 0.05 | -0.14 | -0.07 | 0.16 | -0.05 | -0.02 | -0.05 | -0.01 | 0.04 | 0.11 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 0.72 | -1.62% | 2.19% | 17.4% |
| 2 | -0.75 | 0.56 | -0.86% | 1.25% | 10.0% |
| 5 | -0.43 | 0.60 | -0.50% | 0.95% | 7.5% |
| 10 | -0.21 | 0.65 | -0.25% | 0.77% | 6.1% |
| 20 | -0.02 | 0.70 | -0.02% | 0.63% | 5.0% |
| 40 | 0.19 | 0.79 | 0.25% | 0.54% | 4.3% |
| 60 | 0.30 | 0.84 | 0.41% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | -0.02 | -0.02 | 0.00 | 0.03 | 0.03 | 0.04 | 0.05 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.61 | 0.93 | 1.43 | -1.37 | 1.61 | 0.93 |
| 2013 | 0.40 | -0.32 | -1.07 | 1.69 | -1.48 | -0.32 | -1.07 |
| 2014 | 0.69 | 1.01 | 0.47 | 3.30 | 0.90 | 1.01 | 0.47 |
| 2015 | 0.08 | -1.13 | -1.76 | 0.20 | -2.22 | -1.13 | -1.76 |
| 2016 | -0.19 | 1.69 | 1.09 | 0.35 | -1.87 | 1.69 | 1.09 |
| 2017 | -0.06 | 1.18 | 0.54 | 1.37 | -1.32 | 1.18 | 0.54 |
| 2018 | -0.23 | 1.11 | 0.46 | 0.02 | -2.27 | 1.11 | 0.46 |
| 2019 | -0.18 | 0.66 | 0.08 | -1.02 | -3.10 | 0.66 | 0.08 |
| 2020 | -0.12 | 0.36 | -0.01 | 0.34 | -0.96 | 0.36 | -0.01 |
| 2021 | -0.14 | 2.33 | 1.86 | 0.46 | -1.35 | 2.33 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.84

- Top 1% of name-days: 11% of the gross P&L (14% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.33% against 1.16%).
- Against the market: long side 0.57% a year (Sharpe 0.68), short side 0.61% (Sharpe 0.73; positive = its names lagged the market); long share 49%. Raw: long 8.42%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.11% | -0.13 | 0.35 |
| mid | 62% | 0.71% | 0.80 | 0.34 |
| high | 48% | 0.56% | 0.84 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.075% | -6.5% | 2014 |
| SGRY@2015-10-01 | SGRY | -0.043% | -3.7% | 464 |
| CLR@2007-05-15 | CLR | -0.037% | -3.2% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.035% | -3.0% | 610 |
| IPOA@2017-09-29 | SPCE | -0.035% | -3.0% | 545 |
| YELL@2004-01-02 | YRCW | 0.033% | 2.9% | 1386 |
| X@2004-01-02 | X | 0.033% | 2.9% | 2517 |
| IMMU@2004-01-02 |  | 0.032% | 2.7% | 926 |
| ACAD@2004-05-27 | ACAD | -0.031% | -2.7% | 2245 |
| AGIO@2013-07-24 | AGIO | 0.031% | 2.7% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00261 | 281.1% | -0.7344% | -6.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00178 | 145.0% | -0.2578% | -2.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00289 | 86.9% | 0.2513% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00179 | 140.1% | -0.2503% | -2.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00221 | 110.5% | -0.2440% | -2.1% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00252 | -91.8% | 0.2315% | 2.0% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1977% | 1.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00309 | 61.9% | -0.1911% | -1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00247 | 74.3% | -0.1832% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00060 | 295.4% | -0.1775% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: 26% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.07% against 0.82%).
- Against the market: long side 0.69% a year (Sharpe 1.08), short side 0.13% (Sharpe 0.21; positive = its names lagged the market); long share 84%. Raw: long 8.55%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.16% | -0.21 | 0.35 |
| mid | 58% | 0.48% | 0.68 | 0.34 |
| high | 61% | 0.50% | 0.88 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.039% | -4.7% | 1574 |
| AGIO@2013-07-24 | AGIO | 0.030% | 3.6% | 1868 |
| TCBI@2004-01-02 | TCBI | -0.029% | -3.5% | 2517 |
| CLR@2007-05-15 | CLR | -0.028% | -3.3% | 2517 |
| CTMX@2015-10-08 | CTMX | -0.027% | -3.3% | 946 |
| HEES@2006-01-31 | HEES | 0.026% | 3.2% | 2412 |
| GME@2004-01-02 | GME | 0.026% | 3.1% | 2285 |
| SNTA@2007-02-06 | MDGL | -0.025% | -3.0% | 1319 |
| HP@2004-01-02 | HP | 0.024% | 2.9% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.024% | -2.9% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2579% | -3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2183% | -2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1990% | -2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00107 | 146.0% | -0.1558% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00076 | 171.6% | -0.1305% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1274% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00109 | 114.4% | 0.1242% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1210% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00096 | 121.7% | -0.1171% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1166% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **24,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
