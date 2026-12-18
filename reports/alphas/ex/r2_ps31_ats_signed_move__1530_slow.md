# r2_ps31_ats_signed_move__1530_slow

__1530_reg within PS14's slowest third.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.19 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 15% / 69% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -1.23 |
| Sharpe, net of the cost model ($100M) | -2.21 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | -0.02 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.18 | -0.02 |
| residual Sharpe after momentum and reversal | 0.19 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.01 |
| rank IC x 100 | -0.02 | 0.00 |
| IC t-stat | -0.57 | 0.00 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.06 |
| Sharpe, gross, best-net half-life | 0.08 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 | -1.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **0.19** | 0.09 | -0.08 | 0.22 |
| unsmoothed (h0) | -0.18 | 0.13 | -0.00 | -0.13 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.23 | 0.04 | 0.08 | -0.00 | -0.12 | 0.31 | 0.27 | 0.12 | 0.17 | -0.18 | -0.21 | -0.18 | -0.16 | 0.12 | 0.24 | -1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.98 | -0.18 | -11.64% | 11.17% | 88.6% |
| 2 | -5.61 | -0.75 | -7.49% | 6.25% | 49.6% |
| 5 | -3.99 | -0.60 | -5.26% | 4.23% | 33.5% |
| 10 | -2.97 | -0.39 | -3.76% | 3.01% | 23.9% |
| 20 | -2.17 | -0.20 | -2.58% | 2.10% | 16.6% |
| 40 | -1.55 | -0.02 | -1.72% | 1.45% | 11.5% |
| 60 | -1.25 | 0.08 | -1.34% | 1.17% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.06 | -0.07 | 0.01 | 0.01 | 0.05 | 0.05 | 0.04 | 0.03 | 0.01 | -0.00 | -0.05 | -0.05 | -0.04 | -0.05 | -0.04 | 0.01 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -2.39 | -3.91 | -1.03 | -12.77 | -2.39 | -3.91 |
| 2013 | 0.20 | 0.41 | -1.47 | 1.68 | -11.11 | 0.41 | -1.47 |
| 2014 | -0.02 | 0.55 | -1.21 | 1.42 | -11.70 | 0.55 | -1.21 |
| 2015 | -0.04 | 1.51 | 0.20 | -1.00 | -12.55 | 1.51 | 0.20 |
| 2016 | -0.02 | 1.01 | -0.44 | 0.67 | -10.04 | 1.01 | -0.44 |
| 2017 | -0.06 | 0.17 | -1.40 | 0.06 | -12.18 | 0.17 | -1.40 |
| 2018 | -0.05 | 1.13 | -0.36 | -0.31 | -11.42 | 1.13 | -0.36 |
| 2019 | -0.15 | -1.47 | -2.86 | -1.11 | -11.21 | -1.47 | -2.86 |
| 2020 | -0.19 | -0.79 | -1.59 | -1.46 | -5.68 | -0.79 | -1.59 |
| 2021 | 0.21 | 1.31 | -0.00 | 1.55 | -8.36 | 1.31 | -0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -106% of the gross P&L (15% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.11% against 0.08%).
- Against the market: long side 0.48% a year (Sharpe 0.18), short side -0.40% (Sharpe -0.16; positive = its names lagged the market); long share 564%. Raw: long 8.35%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 355% | 0.30% | 0.41 | 0.39 |
| mid | -20% | -0.02% | -0.03 | 0.29 |
| high | -236% | -0.20% | -0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEL@2007-07-02 | TEL | -0.050% | -59.4% | 2517 |
| ANSS@2004-01-02 | ANSS | -0.047% | -54.9% | 2517 |
| RP@2010-08-12 |  | 0.040% | 47.1% | 2348 |
| EPAM@2012-02-08 | EPAM | 0.040% | 46.9% | 2004 |
| KRNT@2015-04-02 | KRNT | -0.039% | -45.7% | 542 |
| VICR@2004-01-02 | VICR | 0.038% | 45.2% | 550 |
| ROLL@2005-08-10 | ROLL | 0.037% | 43.9% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.037% | 43.6% | 1445 |
| CFCO@2016-07-20 |  | 0.035% | 41.1% | 376 |
| ODFL@2004-01-02 | ODFL | -0.033% | -38.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-29 | IBI@2004-12-16 | IBI | 0.00431 | 39.8% | 0.1715% | 20.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00146 | 92.6% | -0.1355% | -16.0% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | 0.00273 | -48.9% | -0.1333% | -15.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00385 | 33.8% | -0.1302% | -15.4% |  |
| 2012-05-02 | SMSC@2004-01-02 | SMSC | 0.00324 | 38.8% | 0.1257% | 14.8% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.00238 | 47.2% | 0.1126% | 13.3% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | -0.00333 | -33.4% | 0.1111% | 13.1% |  |
| 2021-11-01 | LAUR@2017-02-01 | LAUR | 0.00266 | -41.7% | -0.1110% | -13.1% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | -0.00247 | -44.8% | 0.1107% | 13.1% |  |
| 2020-03-16 | FITB@2004-01-02 | FITB | 0.00495 | -21.8% | -0.1078% | -12.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 114% of the gross P&L (11% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.19% against -0.23%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side -0.21% (Sharpe -0.07; positive = its names lagged the market); long share 6%. Raw: long 7.87%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.01% | 0.01 | 0.41 |
| mid | 29% | -0.07% | -0.10 | 0.28 |
| high | 74% | -0.17% | -0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRNT@2004-01-02 | VRNT | -0.047% | 20.7% | 912 |
| BPOP@2004-01-02 | BPOP | 0.043% | -18.9% | 1388 |
| CNS@2004-08-13 | CNS | 0.042% | -18.5% | 2362 |
| TTEC@2004-01-02 | TTEC | -0.039% | 17.1% | 2154 |
| FCNCA@2004-01-02 | FCNCA | 0.037% | -16.1% | 2487 |
| BLKB@2004-07-22 | BLKB | 0.035% | -15.6% | 1602 |
| HOLI@2008-08-01 | HOLI | -0.035% | 15.4% | 507 |
| CAI@2004-01-02 | CACI | -0.034% | 15.0% | 853 |
| RJF@2004-01-02 | RJF | 0.034% | -14.9% | 2312 |
| SWM@2004-01-02 | SWM | 0.034% | -14.9% | 1711 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00249 | 92.6% | -0.2310% | 10.2% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00270 | 71.5% | -0.1930% | 8.5% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.00333 | -48.9% | 0.1629% | -7.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00233 | 69.6% | -0.1619% | 7.1% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | -0.00327 | -37.8% | 0.1235% | -5.4% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | -0.00341 | 36.0% | -0.1228% | 5.4% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.00307 | -38.6% | -0.1185% | 5.2% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | 0.00353 | -32.9% | -0.1161% | 5.1% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | -0.00340 | -33.5% | 0.1141% | -5.0% |  |
| 2014-09-22 | SIAL@2004-01-02 | SIAL | -0.00338 | 33.2% | -0.1123% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.07 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **29,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
