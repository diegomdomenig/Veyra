# r2_sh14_rally_shorted_divergence__s63_large

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), traded in the more liquid half only (mirror).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.78 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.89 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 46% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.93% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.83 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.74 | 0.69 |
| residual Sharpe after momentum and reversal | 0.78 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.78 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.37 | 0.92 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.28 |
| Sharpe, gross, best-net half-life | 0.91 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.41 |
| best-net half-life | 60 | 40 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.93 | **0.78** | 0.07 | 0.04 | 0.07 |
| unsmoothed (h0) | 0.74 | 0.60 | 0.05 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.09 | -0.06 | 0.01 | 0.13 | 0.23 | -0.14 | 0.03 | 0.09 | -0.07 | -0.04 | -0.05 | 0.01 | 0.10 | 0.12 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 0.74 | -1.43% | 2.17% | 17.3% |
| 2 | -0.28 | 0.72 | -0.38% | 1.10% | 8.8% |
| 5 | -0.02 | 0.75 | -0.03% | 0.79% | 6.3% |
| 10 | 0.17 | 0.82 | 0.22% | 0.62% | 4.9% |
| 20 | 0.34 | 0.90 | 0.46% | 0.50% | 3.9% |
| 40 | 0.45 | 0.93 | 0.60% | 0.40% | 3.2% |
| 60 | 0.45 | 0.91 | 0.61% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.05 | 0.06 | 0.08 | 0.07 | 0.05 | 0.05 | 0.03 | 0.04 | 0.09 | 0.09 | 0.10 | 0.08 | 0.06 | 0.05 | 0.08 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.67 | 1.04 | 2.42 | 0.21 | 1.51 | 0.91 |
| 2013 | -0.26 | 0.18 | -0.39 | -0.45 | -2.88 | 0.44 | -0.11 |
| 2014 | 0.01 | 0.93 | 0.29 | 1.52 | -0.72 | 0.58 | 0.00 |
| 2015 | -0.19 | -0.24 | -0.83 | -0.15 | -2.14 | -0.12 | -0.67 |
| 2016 | 0.21 | 0.78 | 0.24 | 0.75 | -1.25 | 0.97 | 0.47 |
| 2017 | -0.08 | 3.70 | 3.24 | 1.58 | -0.48 | 3.56 | 3.15 |
| 2018 | 0.06 | 1.01 | 0.49 | -0.32 | -2.28 | 0.96 | 0.49 |
| 2019 | 0.14 | 0.32 | -0.22 | 0.04 | -1.82 | 0.28 | -0.24 |
| 2020 | 0.20 | -0.43 | -0.75 | 0.70 | -0.38 | -0.50 | -0.79 |
| 2021 | 0.37 | 2.57 | 2.07 | 1.50 | -0.16 | 2.43 | 1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.93

- Top 1% of name-days: 23% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.16% against 1.25%).
- Against the market: long side 0.32% a year (Sharpe 0.14), short side 0.97% (Sharpe 0.44; positive = its names lagged the market); long share 25%. Raw: long 8.15%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.02 | 0.00 |
| mid | 53% | 0.67% | 0.80 | 0.33 |
| high | 47% | 0.58% | 0.52 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | -0.062% | -5.0% | 1237 |
| CLR@2007-05-15 | CLR | -0.060% | -4.8% | 2517 |
| IMMU@2004-01-02 |  | 0.055% | 4.4% | 775 |
| CCw@2015-06-19 | CC | 0.051% | 4.1% | 1343 |
| GME@2004-01-02 | GME | 0.050% | 4.0% | 2243 |
| NVDA@2004-01-02 | NVDA | 0.047% | 3.8% | 2517 |
| APA@2004-01-02 | APA | -0.046% | -3.7% | 2496 |
| MELI@2007-08-10 | MELI | 0.044% | 3.6% | 2517 |
| XEC@2004-01-02 |  | 0.044% | 3.6% | 2475 |
| ACAD@2004-05-27 | ACAD | -0.042% | -3.4% | 2197 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00328 | 98.0% | 0.3209% | 2.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00264 | -84.5% | 0.2232% | 1.8% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00250 | 81.6% | 0.2039% | 1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00166 | -92.8% | -0.1535% | -1.2% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00141 | 103.9% | 0.1470% | 1.2% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00270 | -53.9% | -0.1452% | -1.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00192 | 73.9% | -0.1417% | -1.1% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00234 | 59.1% | 0.1380% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00139 | 95.2% | 0.1322% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00148 | 87.0% | 0.1283% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 0.92% against 0.99%).
- Against the market: long side 0.18% a year (Sharpe 0.07), short side 0.85% (Sharpe 0.33; positive = its names lagged the market); long share 17%. Raw: long 8.01%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.27 | 0.00 |
| mid | 42% | 0.42% | 0.46 | 0.33 |
| high | 58% | 0.58% | 0.52 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 8.2% | 2173 |
| AVII@2004-01-02 | SRPT | -0.066% | -6.6% | 2191 |
| APA@2004-01-02 | APA | -0.058% | -5.9% | 2495 |
| CLR@2007-05-15 | CLR | -0.058% | -5.9% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.058% | -5.9% | 653 |
| IPOA@2017-09-29 | SPCE | -0.047% | -4.7% | 503 |
| SQ@2015-11-19 | SQ | -0.043% | -4.3% | 1237 |
| IRBT@2005-11-09 | IRBT | -0.040% | -4.1% | 1360 |
| IMMU@2004-01-02 |  | 0.040% | 4.0% | 749 |
| MSTR@2004-01-02 | MSTR | -0.040% | -4.0% | 509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00202 | 134.8% | 0.2725% | 2.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00255 | 98.0% | 0.2497% | 2.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00199 | 92.7% | 0.1848% | 1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00185 | 95.2% | 0.1761% | 1.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00226 | 73.9% | -0.1670% | -1.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00239 | -69.6% | -0.1660% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00056 | 295.4% | 0.1641% | 1.7% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.00296 | -54.2% | 0.1601% | 1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00186 | -84.5% | 0.1575% | 1.6% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00220 | 67.9% | 0.1490% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.82 | 0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **54,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
