# r2_ma21_release_morning_gap__dur_f1530

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: Bw(DUR) x TLT's move to 15:30, orthogonal to the move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.57 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.28 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.32 | 0.05 |
| residual Sharpe after momentum and reversal | 0.57 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.36 |
| rank IC x 100 | 0.08 | -0.09 |
| IC t-stat | 0.36 | -0.31 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.17 |
| Sharpe, gross, best-net half-life | 0.65 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.18 |
| best-net half-life | 20 | 10 |
| style R² | 0.25 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.65 | **0.57** | 0.15 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.32 | 0.31 | -0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.18 | 0.02 | 0.03 | -0.00 | 0.32 | -0.00 | 0.33 | -0.00 | -0.21 | -0.26 | -0.29 | -0.27 | 0.21 | 0.25 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.99 | 0.32 | -3.92% | 4.17% | 33.1% |
| 2 | -1.98 | -0.06 | -3.30% | 3.04% | 24.1% |
| 5 | -1.35 | -0.12 | -2.70% | 2.22% | 17.6% |
| 10 | -0.02 | 0.62 | -0.05% | 1.00% | 7.9% |
| 20 | 0.14 | 0.65 | 0.27% | 0.70% | 5.6% |
| 40 | 0.07 | 0.49 | 0.14% | 0.51% | 4.1% |
| 60 | 0.05 | 0.44 | 0.09% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.19 | 0.05 | -0.31 | -0.11 | 0.03 | -0.11 | 0.41 | 0.24 | 0.25 | 0.16 | -0.11 | 0.06 | -0.45 | 0.01 | -0.02 | -0.02 | 0.18 | 0.02 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.03 | 0.08 | 0.51 | -6.16 | 1.03 | 0.08 |
| 2013 | 0.80 | -1.03 | -2.24 | 1.46 | -6.71 | -1.03 | -2.24 |
| 2014 | 0.41 | 1.00 | 0.45 | 1.21 | -6.85 | 1.00 | 0.45 |
| 2015 | 0.45 | 1.89 | 1.42 | 0.49 | -4.67 | 1.89 | 1.42 |
| 2016 | -0.81 | -0.63 | -1.11 | -1.44 | -6.47 | -0.63 | -1.11 |
| 2017 | -1.21 | -1.06 | -1.96 | -1.80 | -7.12 | -1.06 | -1.96 |
| 2018 | -0.60 | 1.47 | 1.02 | -0.95 | -6.40 | 1.47 | 1.02 |
| 2019 | 0.40 | 0.57 | 0.11 | 0.07 | -3.30 | 0.57 | 0.11 |
| 2020 | 0.95 | 2.82 | 2.41 | 1.99 | -0.41 | 2.82 | 2.41 |
| 2021 | -0.34 | -0.28 | -0.72 | -0.34 | -4.71 | -0.28 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.65

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.31% against 1.22%).
- Against the market: long side 1.33% a year (Sharpe 1.14), short side -0.12% (Sharpe -0.08; positive = its names lagged the market); long share 110%. Raw: long 9.20%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.28% | 0.36 | 0.30 |
| mid | 27% | 0.33% | 0.34 | 0.33 |
| high | 50% | 0.61% | 0.54 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.164% | -13.4% | 2278 |
| CLNE@2007-05-25 | CLNE | 0.078% | 6.4% | 1128 |
| AMC@2013-12-18 | AMC | -0.059% | -4.8% | 1167 |
| SPWRA@2008-09-30 | SPWR | 0.047% | 3.9% | 2326 |
| GPRE@2006-03-15 | GPRE | -0.046% | -3.8% | 1547 |
| LC@2014-12-11 | LC | -0.046% | -3.7% | 580 |
| TDSC@2004-01-02 | DDD | 0.043% | 3.5% | 2281 |
| ARWR@2004-09-03 | ARWR | 0.042% | 3.4% | 1107 |
| ALGN@2004-01-02 | ALGN | 0.036% | 2.9% | 2517 |
| AR@2013-10-10 | AR | 0.036% | 2.9% | 1143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.02409 | 37.8% | 0.9099% | 7.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00351 | 134.8% | -0.4729% | -3.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00323 | 103.9% | -0.3354% | -2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00350 | 92.7% | -0.3249% | -2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00326 | 95.2% | -0.3105% | -2.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00430 | 67.9% | -0.2919% | -2.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00438 | -60.0% | 0.2630% | 2.2% |  |
| 2020-08-24 | NBR@2004-01-02 | NBR | 0.01460 | 17.8% | 0.2597% | 2.1% |  |
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.01497 | -16.7% | -0.2502% | -2.0% |  |
| 2020-08-18 | NBR@2004-01-02 | NBR | 0.01461 | -17.0% | -0.2484% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 117% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.32% against 0.29%).
- Against the market: long side 0.10% a year (Sharpe 0.16), short side 0.19% (Sharpe 0.35; positive = its names lagged the market); long share 35%. Raw: long 1.11%, short -0.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.03% | 0.10 | 0.06 |
| mid | 42% | 0.12% | 0.32 | 0.06 |
| high | 46% | 0.14% | 0.26 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.028% | -9.5% | 436 |
| IMMU@2004-01-02 | IMMU | 0.014% | 4.9% | 123 |
| CPS@2013-10-17 | CPS | 0.012% | 4.2% | 217 |
| VPRT@2005-09-30 | CMPR | 0.012% | 4.0% | 479 |
| GME@2004-01-02 | GME | -0.012% | -4.0% | 432 |
| OLN@2004-01-02 | OLN | 0.011% | 3.9% | 479 |
| CYTK@2004-04-29 | CYTK | -0.010% | -3.5% | 169 |
| MTDR@2012-02-02 | MTDR | -0.010% | -3.5% | 317 |
| PCR@2004-01-02 | TPC | 0.010% | 3.5% | 479 |
| RAD@2004-01-02 | RAD | 0.010% | 3.4% | 227 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | 0.00191 | -61.3% | -0.1169% | -4.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00127 | -84.5% | 0.1075% | 3.7% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 3.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00140 | -64.1% | -0.0900% | -3.1% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00223 | 37.3% | 0.0831% | 2.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00131 | 60.8% | 0.0794% | 2.7% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00131 | 50.9% | -0.0666% | -2.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00079 | 83.9% | -0.0665% | -2.3% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00098 | -62.3% | -0.0611% | -2.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00101 | 58.7% | -0.0592% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.22 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **41,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
