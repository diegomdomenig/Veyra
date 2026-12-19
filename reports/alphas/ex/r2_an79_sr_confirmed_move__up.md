# r2_an79_sr_confirmed_move__up

As main on up moves only (z[d] >= 2.5).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.81 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.97 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 22% / 33% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.90 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.31 |
| residual Sharpe after momentum and reversal | 0.81 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.94 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 2.96 | 2.97 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.02 |
| Sharpe, gross, best-net half-life | 0.92 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.92 | **0.81** | 0.23 | 0.02 | 0.23 |
| unsmoothed (h0) | 0.32 | 0.13 | 0.20 | 0.14 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | -0.02 | 0.03 | 0.03 | -0.02 | 0.46 | -0.06 | 0.26 | 0.07 | -0.26 | -0.23 | -0.14 | -0.18 | 0.16 | 0.27 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.32 | -2.87% | 3.84% | 30.5% |
| 2 | -0.60 | 0.15 | -2.14% | 2.44% | 19.4% |
| 5 | -0.26 | 0.36 | -0.83% | 1.73% | 13.7% |
| 10 | 0.07 | 0.60 | 0.19% | 1.21% | 9.6% |
| 20 | 0.37 | 0.82 | 0.89% | 0.82% | 6.5% |
| 40 | 0.54 | 0.92 | 1.17% | 0.57% | 4.5% |
| 60 | 0.57 | 0.92 | 1.19% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.10 | 0.05 | 0.04 | 0.07 | 0.02 | 0.01 | 0.04 | 0.08 | 0.09 | 0.12 | 0.12 | 0.16 | 0.13 | 0.14 | 0.13 | 0.09 | 0.08 | 0.07 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.72 | 1.34 | 0.57 | -0.50 | 1.62 | 1.28 |
| 2013 | 0.12 | 0.66 | 0.20 | 0.36 | -1.29 | 0.46 | 0.04 |
| 2014 | 0.07 | 1.70 | 1.18 | 1.57 | 0.22 | 1.50 | 1.02 |
| 2015 | 0.10 | 1.56 | 1.12 | -0.48 | -1.76 | 1.74 | 1.33 |
| 2016 | 0.05 | 0.04 | -0.32 | 1.53 | 0.50 | -0.04 | -0.38 |
| 2017 | 0.13 | 1.49 | 1.07 | 0.16 | -1.22 | 1.61 | 1.21 |
| 2018 | 0.06 | 1.93 | 1.55 | -0.32 | -1.47 | 1.85 | 1.51 |
| 2019 | -0.13 | -0.24 | -0.60 | -0.38 | -1.45 | -0.22 | -0.56 |
| 2020 | 0.22 | 0.45 | 0.12 | -0.36 | -1.08 | 0.68 | 0.37 |
| 2021 | 0.52 | 0.60 | 0.31 | 0.73 | -0.03 | 0.60 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.92

- Top 1% of name-days: 62% of the gross P&L (22% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.03% against 1.99%).
- Against the market: long side 1.46% a year (Sharpe 0.61), short side 0.50% (Sharpe 0.28; positive = its names lagged the market); long share 74%. Raw: long 9.33%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.61% | 0.74 | 0.13 |
| mid | 11% | 0.21% | 0.17 | 0.31 |
| high | 59% | 1.17% | 0.72 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.124% | 6.2% | 2517 |
| ONCE@2015-01-30 |  | 0.099% | 5.0% | 974 |
| TSLA@2010-06-29 | TSLA | 0.089% | 4.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.083% | -4.2% | 2323 |
| ICPT@2012-10-11 | ICPT | 0.079% | 4.0% | 2006 |
| ARWR@2004-09-03 | ARWR | 0.078% | 3.9% | 921 |
| AVAN@2008-04-07 | CLDX | 0.071% | 3.5% | 901 |
| AMED@2004-01-02 | AMED | 0.069% | 3.5% | 2517 |
| MRVL@2004-01-02 | MRVL | 0.065% | 3.3% | 2517 |
| JUNO@2014-12-19 |  | 0.065% | 3.2% | 522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00585 | 120.1% | 0.7028% | 3.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00896 | 74.1% | -0.6642% | -3.3% |  |
| 2018-10-18 | ECYT@2011-02-04 | ECYT | 0.00843 | 50.4% | 0.4249% | 2.1% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.01542 | 22.0% | 0.3395% | 1.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00437 | 70.0% | 0.3058% | 1.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00453 | 67.1% | 0.3043% | 1.5% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.01254 | 24.0% | 0.3013% | 1.5% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00685 | -43.6% | -0.2991% | -1.5% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00460 | -64.0% | -0.2944% | -1.5% |  |
| 2017-11-02 | JUNO@2014-12-19 | JUNO | 0.01214 | 24.0% | 0.2915% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -92% of the gross P&L (15% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.56% against 1.22%).
- Against the market: long side 0.18% a year (Sharpe 0.05), short side 1.07% (Sharpe 0.31; positive = its names lagged the market); long share 14%. Raw: long 8.03%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.85% | 0.49 | 0.13 |
| mid | 33% | 0.40% | 0.16 | 0.33 |
| high | -3% | -0.03% | -0.01 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.252% | -20.6% | 400 |
| FTCH@2018-09-21 | FTCH | 0.176% | 14.4% | 42 |
| ADBE@2004-01-02 | ADBE | 0.156% | 12.8% | 495 |
| HAQ.U@2005-07-29 | ALT | -0.131% | -10.7% | 21 |
| FNSR@2004-01-02 | FNSR | 0.129% | 10.5% | 326 |
| SEMG@2010-11-11 | SEMG | 0.125% | 10.3% | 107 |
| SPLK@2012-04-19 | SPLK | -0.124% | -10.1% | 378 |
| RDUS@2014-06-06 | RDUS | -0.118% | -9.6% | 217 |
| PRTA@2012-12-21 | PRTA | -0.114% | -9.4% | 216 |
| P@2011-06-15 | P | -0.114% | -9.3% | 126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.01962 | -68.8% | -1.3499% | -11.1% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.03036 | -38.1% | -1.1554% | -9.5% |  |
| 2016-10-17 | PTCT@2013-06-20 | PTCT | -0.02685 | -39.9% | 1.0723% | 8.8% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02618 | 35.5% | -0.9293% | -7.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01620 | -55.0% | 0.8913% | 7.3% |  |
| 2015-06-22 | AMBA@2012-10-10 | AMBA | -0.03965 | -20.9% | 0.8302% | 6.8% |  |
| 2017-04-12 | RIMM@2004-01-02 | BBRY | 0.05191 | 16.0% | 0.8292% | 6.8% |  |
| 2016-09-20 | AERI@2013-10-25 | AERI | 0.05958 | 13.1% | 0.7788% | 6.4% |  |
| 2020-01-07 | APA@2004-01-02 | APA | -0.02894 | 26.8% | -0.7753% | -6.4% |  |
| 2020-07-09 | FTCH@2018-09-21 | FTCH | 0.05533 | 13.9% | 0.7706% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **94,663**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
