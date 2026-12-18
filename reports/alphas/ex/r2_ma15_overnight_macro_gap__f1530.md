# r2_ma15_overnight_macro_gap__f1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the factors' moves to 15:30 where the ETF has a 15:30 price (TLT, USO, GLD; overnight for CRD and USD), orthogonal to the stock's residual move to 15:30.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 13% / 22% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 15.1% |
| cost-model cost a year | 4.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | -0.01 |
| residual Sharpe after momentum and reversal | 0.32 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.25 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -0.53 | -0.65 |
| P&L t-stat, gross, unsmoothed | 0.40 | -0.03 |
| Sharpe, gross, best-net half-life | 0.40 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.32** | 0.19 | -0.03 | 0.18 |
| unsmoothed (h0) | 0.12 | 0.15 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.20 | 0.02 | 0.01 | 0.06 | -0.03 | 0.32 | 0.04 | 0.20 | 0.07 | -0.23 | -0.28 | -0.23 | -0.19 | 0.19 | 0.21 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.80 | 0.12 | -15.87% | 15.86% | 125.9% |
| 2 | -5.27 | -0.02 | -10.55% | 10.26% | 81.4% |
| 5 | -3.57 | 0.03 | -7.12% | 6.93% | 55.0% |
| 10 | -2.56 | 0.05 | -5.13% | 4.97% | 39.5% |
| 20 | -1.71 | 0.15 | -3.41% | 3.46% | 27.5% |
| 40 | -1.04 | 0.27 | -2.09% | 2.38% | 18.9% |
| 60 | -0.64 | 0.40 | -1.32% | 1.91% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.17 | -0.10 | 0.02 | -0.03 | 0.04 | 0.04 | 0.07 | 0.02 | 0.10 | 0.01 | 0.02 | 0.19 | -0.20 | -0.06 | 0.13 | -0.06 | -0.11 | -0.11 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -0.06 | -1.94 | 1.80 | -12.46 | -0.06 | -1.94 |
| 2013 | -0.02 | 0.25 | -1.95 | 0.13 | -16.70 | 0.25 | -1.95 |
| 2014 | -0.25 | 1.75 | 0.13 | -1.03 | -16.45 | 1.75 | 0.13 |
| 2015 | -0.32 | 1.43 | 0.82 | -0.87 | -7.80 | 1.43 | 0.82 |
| 2016 | -0.36 | -0.93 | -1.70 | -0.24 | -6.01 | -0.93 | -1.70 |
| 2017 | -0.31 | -0.47 | -2.30 | -1.03 | -12.57 | -0.47 | -2.30 |
| 2018 | -0.12 | -0.68 | -2.22 | -0.46 | -11.81 | -0.68 | -2.22 |
| 2019 | 0.26 | -0.14 | -1.16 | 0.75 | -7.80 | -0.14 | -1.16 |
| 2020 | 0.31 | 1.57 | 1.08 | 1.33 | -3.03 | 1.57 | 1.08 |
| 2021 | -0.12 | 0.72 | -0.57 | 0.01 | -6.48 | 0.72 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 59% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.82% against 0.83%).
- Against the market: long side 0.99% a year (Sharpe 0.83), short side -0.16% (Sharpe -0.12; positive = its names lagged the market); long share 120%. Raw: long 8.86%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.26% | -0.29 | 0.30 |
| mid | 86% | 0.71% | 0.72 | 0.33 |
| high | 46% | 0.38% | 0.34 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.069% | 8.2% | 291 |
| TROX@2012-06-18 | TROX | 0.044% | 5.2% | 1340 |
| CLNE@2007-05-25 | CLNE | 0.044% | 5.2% | 1136 |
| REGI@2012-01-19 | REGI | -0.043% | -5.2% | 1782 |
| XENT@2014-07-24 | XENT | 0.042% | 5.1% | 1299 |
| RTRX@2014-01-10 | TVTX | -0.042% | -5.1% | 1341 |
| AR@2013-10-10 | AR | 0.040% | 4.8% | 1150 |
| ARIA@2004-01-02 |  | -0.035% | -4.2% | 1173 |
| P@2011-06-15 |  | 0.033% | 3.9% | 1320 |
| MSTR@2004-01-02 | MSTR | 0.032% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.01352 | 37.8% | 0.5106% | 6.1% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | -0.01330 | 27.5% | -0.3660% | -4.4% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.01026 | 30.3% | 0.3113% | 3.7% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01109 | 21.9% | 0.2424% | 2.9% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00351 | 57.1% | 0.2005% | 2.4% |  |
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.00820 | 23.1% | 0.1897% | 2.3% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.00840 | 22.5% | 0.1894% | 2.3% |  |
| 2016-05-26 | OVAS@2013-04-30 | OVAS | -0.00629 | -29.1% | 0.1833% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1778% | 2.1% |  |
| 2016-11-03 | XENT@2014-07-24 | XENT | 0.01572 | 10.8% | 0.1694% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 222% of the gross P&L (11% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.21% against 0.24%).
- Against the market: long side 0.55% a year (Sharpe 0.41), short side -0.31% (Sharpe -0.25; positive = its names lagged the market); long share 230%. Raw: long 8.44%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | -0.13% | -0.16 | 0.30 |
| mid | 110% | 0.26% | 0.29 | 0.33 |
| high | 46% | 0.11% | 0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.031% | -12.8% | 985 |
| ABMD@2004-01-02 | ABMD | -0.030% | -12.3% | 2515 |
| SM@2004-01-02 | SM | -0.029% | -12.0% | 2307 |
| CIR@2004-01-02 | CIR | 0.028% | 11.7% | 2454 |
| LCC@2005-09-27 | AAL | 0.026% | 10.6% | 2516 |
| CMTL@2004-01-02 | CMTL | 0.024% | 10.1% | 2517 |
| PENN@2004-01-02 | PENN | 0.024% | 10.0% | 2517 |
| MUR@2004-01-02 | MUR | -0.024% | -10.0% | 2517 |
| OAS@2010-06-17 | OAS | -0.023% | -9.6% | 1739 |
| DDS@2004-01-02 | DDS | -0.022% | -9.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1612% | 6.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1427% | -5.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00106 | 130.0% | 0.1380% | 5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00092 | 134.8% | -0.1235% | -5.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1111% | 4.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00111 | 98.0% | -0.1087% | -4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1053% | -4.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00120 | -84.5% | -0.1018% | -4.2% | yes |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00155 | -61.3% | -0.0951% | -4.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00092 | 99.8% | 0.0916% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.14 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **23,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
