# r2_ma4_credit_leads_equity__mkt_k1

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 1), un-demeaned exposure, market (and style) neutral.

Family MA, catalogue idea MA4; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.54 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 14% / 10% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 19.2% |
| cost-model cost a year | 8.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.67% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.81.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.34 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.62 | 0.29 |
| residual Sharpe after momentum and reversal | 0.54 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.33 |
| rank IC x 100 | 0.23 | 0.18 |
| IC t-stat | 1.45 | 0.75 |
| P&L t-stat, gross, unsmoothed | 1.96 | 0.88 |
| Sharpe, gross, best-net half-life | 0.57 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.54** | 0.20 | -0.04 | 0.16 |
| unsmoothed (h0) | 0.62 | 0.65 | 0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.17 | 0.09 | 0.01 | 0.02 | -0.01 | 0.37 | 0.07 | 0.29 | 0.01 | -0.24 | -0.32 | -0.28 | -0.30 | 0.22 | 0.27 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.00 | 0.62 | -11.42% | 12.86% | 102.1% |
| 2 | -2.86 | 0.54 | -8.18% | 9.42% | 74.7% |
| 5 | -2.00 | 0.40 | -5.58% | 6.42% | 51.0% |
| 10 | -1.27 | 0.51 | -3.62% | 4.80% | 38.1% |
| 20 | -0.80 | 0.56 | -2.27% | 3.61% | 28.7% |
| 40 | -0.44 | 0.63 | -1.29% | 2.87% | 22.8% |
| 60 | -0.32 | 0.57 | -0.96% | 2.42% | 19.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | -0.01 | 0.14 | 0.15 | 0.01 | -0.13 | 0.06 | 0.15 | -0.08 | 0.14 | -0.06 | -0.07 | -0.03 | 0.01 | -0.15 | -0.11 | 0.01 | -0.10 | -0.16 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.58 | 0.31 | -1.90 | -1.37 | -8.06 | 0.29 | -1.68 |
| 2013 | 0.39 | 0.81 | -1.65 | 1.49 | -7.97 | 0.97 | -0.98 |
| 2014 | 1.01 | 2.88 | 1.96 | 2.77 | -2.58 | 2.79 | 1.94 |
| 2015 | -0.54 | 0.75 | -0.10 | -0.64 | -4.51 | 1.08 | 0.49 |
| 2016 | -0.53 | -0.03 | -0.91 | -0.47 | -4.34 | -0.40 | -1.09 |
| 2017 | 0.63 | 0.93 | 0.26 | 0.82 | -5.55 | 0.87 | 0.27 |
| 2018 | 0.46 | 0.44 | -0.89 | 1.00 | -3.52 | -0.11 | -1.33 |
| 2019 | 0.80 | 0.70 | 0.01 | 0.74 | -3.07 | 0.68 | 0.07 |
| 2020 | 0.35 | 1.03 | 0.31 | 1.23 | -1.67 | 1.20 | 0.70 |
| 2021 | 0.32 | -0.34 | -1.85 | 1.15 | -4.64 | -0.67 | -2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 49% of the gross P&L (14% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.77% against 1.83%).
- Against the market: long side 1.15% a year (Sharpe 0.78), short side 0.68% (Sharpe 0.35; positive = its names lagged the market); long share 63%. Raw: long 9.02%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.72% | 0.63 | 0.32 |
| mid | 18% | 0.33% | 0.26 | 0.33 |
| high | 43% | 0.79% | 0.48 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.237% | 13.0% | 1173 |
| NLS@2004-01-02 | NLS | 0.059% | 3.2% | 793 |
| MRNA@2018-12-07 | MRNA | -0.059% | -3.2% | 207 |
| APPY@2007-08-28 | RIOT | 0.058% | 3.2% | 251 |
| CDE@2004-01-02 | CDE | -0.056% | -3.1% | 1968 |
| EGRX@2014-02-12 | EGRX | -0.049% | -2.7% | 1362 |
| EXPR@2010-05-13 | EXPR | -0.047% | -2.6% | 1696 |
| ARWR@2004-09-03 | ARWR | -0.047% | -2.6% | 1111 |
| BLUE@2013-06-19 | BLUE | 0.047% | 2.6% | 1551 |
| ICHR@2016-12-09 | ICHR | 0.046% | 2.5% | 711 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.05855 | -41.2% | 2.4123% | 13.2% |  |
| 2021-03-11 | MRNA@2018-12-07 | MRNA | -0.05313 | 8.3% | -0.4389% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00315 | 134.8% | -0.4243% | -2.3% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.03592 | -11.1% | 0.4001% | 2.2% |  |
| 2015-11-05 | BLUE@2013-06-19 | BLUE | -0.01489 | -22.0% | 0.3268% | 1.8% |  |
| 2019-03-11 | ICHR@2016-12-09 | ICHR | 0.04465 | 7.2% | 0.3232% | 1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00347 | 92.7% | -0.3215% | -1.8% |  |
| 2016-08-09 | EGRX@2014-02-12 | EGRX | -0.02193 | 14.6% | -0.3206% | -1.8% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | -0.01052 | -30.0% | 0.3156% | 1.7% |  |
| 2014-06-10 | UNXLD@2010-12-10 | UNXL | 0.01959 | 15.0% | 0.2931% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.72% against 1.69%).
- Against the market: long side 1.39% a year (Sharpe 0.87), short side 0.31% (Sharpe 0.19; positive = its names lagged the market); long share 82%. Raw: long 9.27%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.53% | 0.53 | 0.31 |
| mid | 24% | 0.40% | 0.33 | 0.33 |
| high | 45% | 0.76% | 0.52 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | 0.045% | 2.6% | 1257 |
| ESPR@2013-06-26 | ESPR | -0.037% | -2.2% | 1446 |
| LL@2007-11-09 | LL | 0.037% | 2.2% | 2075 |
| CEMP@2012-02-03 | CEMP | -0.033% | -2.0% | 166 |
| ASPS@2009-08-10 | ASPS | 0.032% | 1.9% | 1909 |
| GME@2004-01-02 | GME | 0.030% | 1.8% | 2285 |
| YELL@2004-01-02 | YRCW | 0.029% | 1.7% | 1386 |
| CRR@2004-01-02 | CRR | 0.028% | 1.6% | 1721 |
| NVDA@2004-01-02 | NVDA | 0.027% | 1.6% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.027% | -1.6% | 1425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00165 | 134.8% | -0.2222% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00206 | -84.5% | -0.1739% | -1.0% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00194 | 88.3% | -0.1710% | -1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00161 | 103.9% | 0.1673% | 1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00162 | 92.7% | -0.1499% | -0.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00167 | -86.4% | 0.1445% | 0.9% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00183 | 73.9% | 0.1352% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1306% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00075 | 172.2% | -0.1292% | -0.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00180 | 67.9% | 0.1223% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.19 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **16,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
