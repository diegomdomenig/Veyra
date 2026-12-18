# r2_ma4_credit_leads_equity__big

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: main score only on days with a large 3-session credit shock (|z| > 1); flat on other days.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 13% / -18% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / -0.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.21 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.09 | -0.21 |
| residual Sharpe after momentum and reversal | 0.19 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.22 |
| rank IC x 100 | 0.16 | 0.08 |
| IC t-stat | 0.88 | 0.27 |
| P&L t-stat, gross, unsmoothed | 0.27 | -0.56 |
| Sharpe, gross, best-net half-life | 0.30 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.19** | 0.19 | -0.03 | 0.21 |
| unsmoothed (h0) | 0.09 | 0.16 | 0.02 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.22 | 0.19 | -0.01 | 0.07 | -0.09 | 0.41 | 0.04 | 0.44 | -0.01 | -0.25 | -0.37 | -0.26 | -0.35 | 0.29 | 0.41 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.03 | 0.09 | -3.50% | 3.54% | 28.1% |
| 2 | -1.46 | 0.16 | -2.42% | 2.51% | 19.9% |
| 5 | -1.00 | 0.03 | -1.80% | 1.63% | 12.9% |
| 10 | -0.55 | 0.22 | -1.02% | 1.19% | 9.4% |
| 20 | -0.36 | 0.19 | -0.70% | 0.81% | 6.4% |
| 40 | -0.24 | 0.21 | -0.45% | 0.59% | 4.7% |
| 60 | -0.11 | 0.30 | -0.21% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.00 | -0.05 | -0.09 | -0.03 | -0.11 | 0.12 | 0.20 | -0.00 | -0.03 | -0.14 | -0.10 | -0.26 | -0.14 | -0.06 | 0.18 | -0.05 | 0.17 | -0.13 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | -0.32 | -0.95 | -0.67 | -4.86 | -0.32 | -0.95 |
| 2013 | 0.06 | -1.25 | -2.22 | 0.62 | -7.00 | -1.25 | -2.22 |
| 2014 | 0.16 | 1.36 | 0.76 | 0.78 | -4.55 | 1.36 | 0.76 |
| 2015 | 0.31 | 0.44 | 0.01 | 0.10 | -2.59 | 0.44 | 0.01 |
| 2016 | 0.05 | -0.25 | -0.55 | 0.19 | -1.79 | -0.25 | -0.55 |
| 2017 | 0.60 | 0.26 | -0.28 | 1.51 | -3.73 | 0.26 | -0.28 |
| 2018 | 0.51 | -0.21 | -0.94 | 1.00 | -3.79 | -0.21 | -0.94 |
| 2019 | -0.53 | 1.07 | 0.59 | -1.56 | -5.78 | 1.07 | 0.59 |
| 2020 | 0.41 | 1.79 | 1.57 | -0.24 | -1.99 | 1.79 | 1.57 |
| 2021 | 0.70 | -0.76 | -1.02 | 0.59 | -1.99 | -0.76 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 44% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.69% against 0.55%).
- Against the market: long side 0.86% a year (Sharpe 0.80), short side -0.31% (Sharpe -0.22; positive = its names lagged the market); long share 157%. Raw: long 8.73%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.39% | 0.43 | 0.31 |
| mid | 4% | 0.02% | 0.03 | 0.33 |
| high | 25% | 0.14% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.111% | -20.1% | 2285 |
| RAME@2006-05-09 | HK | -0.072% | -13.0% | 472 |
| SGY@2004-01-02 | SGY | 0.059% | 10.7% | 1021 |
| ARWR@2004-09-03 | ARWR | -0.046% | -8.4% | 1099 |
| ALGN@2004-01-02 | ALGN | 0.041% | 7.5% | 2517 |
| WLL@2004-01-02 | WLL | -0.041% | -7.4% | 2075 |
| CUTR@2004-03-31 | CUTR | 0.035% | 6.4% | 998 |
| SCH@2004-01-02 | SCHW | -0.035% | -6.4% | 2517 |
| RDN@2004-01-02 | RDN | 0.035% | 6.3% | 2251 |
| NTLA@2016-05-06 | NTLA | 0.034% | 6.3% | 732 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00273 | 134.8% | -0.3685% | -6.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00465 | -62.9% | -0.2924% | -5.3% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00507 | -53.9% | -0.2732% | -5.0% |  |
| 2018-10-29 | DNR@2004-01-02 | DNR | -0.01090 | -23.7% | 0.2580% | 4.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00273 | 92.7% | -0.2531% | -4.6% |  |
| 2016-10-21 | SGY@2004-01-02 | SGY | -0.00689 | -35.0% | 0.2412% | 4.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00264 | 91.1% | -0.2403% | -4.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2299% | 4.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00225 | 95.2% | -0.2144% | -3.9% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00572 | 36.0% | 0.2061% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.15% against 0.10%).
- Against the market: long side 0.38% a year (Sharpe 0.53), short side -0.28% (Sharpe -0.37; positive = its names lagged the market); long share 368%. Raw: long 4.72%, short -4.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -201% | -0.21% | -0.42 | 0.08 |
| mid | 39% | 0.04% | 0.07 | 0.09 |
| high | 262% | 0.27% | 0.37 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COHR@2004-01-02 | COHR | 0.023% | 22.4% | 691 |
| ESIO@2004-01-02 |  | 0.021% | 20.3% | 218 |
| PTCT@2013-06-20 | PTCT | 0.019% | 18.4% | 405 |
| DK@2006-05-04 | DK | -0.018% | -17.3% | 691 |
| PLAY@2014-10-10 | PLAY | 0.017% | 16.1% | 343 |
| ATRO@2004-01-02 | ATRO | -0.016% | -15.7% | 442 |
| VSTO@2015-02-10 | VSTO | 0.016% | 15.3% | 334 |
| PFGC@2015-10-01 | PFGC | 0.016% | 15.2% | 266 |
| RETA@2016-05-26 | RETA | -0.015% | -15.0% | 115 |
| LAKE@2004-01-02 | LAKE | 0.015% | 14.6% | 68 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1181% | -11.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00126 | 91.1% | 0.1147% | 11.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00162 | -61.3% | -0.0991% | -9.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00152 | -64.1% | -0.0977% | -9.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00115 | 83.9% | -0.0966% | -9.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00080 | 114.4% | -0.0914% | -8.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00084 | 99.8% | -0.0840% | -8.2% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00199 | 37.3% | 0.0742% | 7.2% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00098 | 69.6% | -0.0682% | -6.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00076 | -87.3% | -0.0660% | -6.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.23 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **14,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
