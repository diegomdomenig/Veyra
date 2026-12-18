# r2_ps55_rev_gate_illiq_shock__1530_gate_top

__1530_gate within the more liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.83 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 16% / 50% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 11.3% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.40 |
| residual Sharpe after momentum and reversal | 0.83 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.51 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.54 | 1.28 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.29 |
| Sharpe, gross, best-net half-life | 0.72 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.83** | 0.08 | -0.09 | 0.08 |
| unsmoothed (h0) | 0.47 | 0.67 | -0.02 | -0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.12 | -0.04 | -0.04 | 0.04 | 0.21 | 0.21 | -0.05 | 0.18 | -0.07 | -0.08 | -0.08 | -0.07 | 0.04 | 0.16 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.86 | 0.47 | -10.94% | 11.34% | 90.0% |
| 2 | -3.96 | 0.65 | -5.90% | 6.62% | 52.5% |
| 5 | -2.56 | 0.59 | -3.88% | 4.52% | 35.9% |
| 10 | -1.70 | 0.60 | -2.61% | 3.28% | 26.0% |
| 20 | -0.97 | 0.68 | -1.53% | 2.36% | 18.7% |
| 40 | -0.47 | 0.71 | -0.78% | 1.71% | 13.6% |
| 60 | -0.25 | 0.72 | -0.43% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.04 | -0.01 | -0.05 | -0.03 | -0.02 | -0.02 | 0.01 | -0.08 | -0.00 | -0.02 | 0.08 | -0.01 | -0.02 | 0.07 | 0.04 | 0.02 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.09 | -0.76 | -1.27 | -11.66 | 0.09 | -0.76 |
| 2013 | -0.04 | -0.33 | -1.78 | 0.28 | -9.76 | -0.33 | -1.78 |
| 2014 | 0.07 | 0.33 | -0.99 | 0.36 | -9.88 | 0.33 | -0.99 |
| 2015 | -0.08 | 0.00 | -1.18 | -0.87 | -9.93 | 0.00 | -1.18 |
| 2016 | 0.26 | 2.41 | 1.37 | 1.43 | -7.21 | 2.41 | 1.37 |
| 2017 | 0.10 | 1.39 | 0.15 | 0.77 | -10.35 | 1.39 | 0.15 |
| 2018 | 0.15 | 1.12 | -0.06 | 1.51 | -8.63 | 1.12 | -0.06 |
| 2019 | 0.04 | 0.47 | -0.77 | 0.64 | -9.95 | 0.47 | -0.77 |
| 2020 | 0.15 | 0.11 | -0.63 | 0.30 | -5.04 | 0.11 | -0.63 |
| 2021 | 0.20 | 1.53 | 0.90 | 1.30 | -4.70 | 1.53 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 88% of the gross P&L (16% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.11% against 1.25%).
- Against the market: long side 0.68% a year (Sharpe 0.33), short side 0.57% (Sharpe 0.32; positive = its names lagged the market); long share 54%. Raw: long 8.53%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.06% | 0.49 | 0.01 |
| mid | 7% | 0.09% | 0.08 | 0.36 |
| high | 88% | 1.10% | 0.79 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | -0.136% | -10.9% | 39 |
| GME@2004-01-02 | GME | 0.104% | 8.3% | 2284 |
| APPY@2007-08-28 | RIOT | 0.103% | 8.2% | 437 |
| CCw@2015-06-19 | CC | 0.100% | 8.0% | 1384 |
| TSLA@2010-06-29 | TSLA | 0.090% | 7.2% | 2517 |
| IPOC@2020-06-12 | CLOV | 0.089% | 7.1% | 127 |
| AVII@2004-01-02 | SRPT | 0.082% | 6.6% | 2327 |
| MARA@2014-07-28 | MARA | 0.079% | 6.3% | 250 |
| MVIS@2004-01-02 | MVIS | 0.062% | 5.0% | 231 |
| SHOP@2015-05-21 | SHOP | 0.057% | 4.6% | 1358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00923 | 140.1% | -1.2939% | -10.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00812 | 85.8% | 0.6969% | 5.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00327 | 199.7% | 0.6523% | 5.2% |  |
| 2021-02-16 | MVIS@2004-01-02 | MVIS | 0.01301 | 29.4% | 0.3824% | 3.1% |  |
| 2021-02-11 | MVIS@2004-01-02 | MVIS | 0.01204 | 30.8% | 0.3708% | 3.0% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.01164 | 31.8% | 0.3705% | 3.0% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.01306 | -27.7% | -0.3622% | -2.9% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.01024 | 32.4% | 0.3324% | 2.7% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01045 | 30.7% | -0.3206% | -2.6% |  |
| 2021-02-08 | MVIS@2004-01-02 | MVIS | 0.01030 | 27.6% | 0.2839% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 98% of the gross P&L (11% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.62% against 0.65%).
- Against the market: long side 0.19% a year (Sharpe 0.10), short side 0.46% (Sharpe 0.25; positive = its names lagged the market); long share 29%. Raw: long 8.07%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 28% | 0.18% | 0.21 | 0.34 |
| high | 72% | 0.47% | 0.41 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.053% | 8.1% | 1619 |
| Z@2011-07-20 | Z | 0.049% | 7.6% | 2390 |
| KSS@2004-01-02 | KSS | 0.047% | 7.2% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.047% | -7.2% | 2062 |
| OAS@2010-06-17 | OAS | 0.045% | 6.9% | 1907 |
| CVEw@2009-11-17 | CVE | 0.043% | 6.7% | 2108 |
| WLL@2004-01-02 | WLL | 0.042% | 6.5% | 1968 |
| OSTK@2004-01-02 | OSTK | 0.040% | 6.2% | 887 |
| CLB@2004-01-02 | CLB | -0.039% | -6.0% | 2020 |
| NFLX@2004-01-02 | NFLX | 0.039% | 6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00205 | 98.0% | -0.2004% | -3.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00140 | 108.0% | -0.1516% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00162 | -92.8% | 0.1506% | 2.3% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1435% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1399% | -2.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00097 | 140.1% | -0.1358% | -2.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00199 | 66.3% | 0.1320% | 2.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00193 | 67.6% | -0.1306% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00096 | 134.8% | -0.1292% | -2.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00149 | -86.4% | 0.1290% | 2.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **59,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
