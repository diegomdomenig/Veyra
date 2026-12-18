# r2_ma15_overnight_macro_gap__rel_f1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__f1530`` (factor moves to 15:30 where available, orthogonal to the move to 15:30) only on 08:30 headline release sessions; flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.64 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.64 |
| residual Sharpe after momentum and reversal | 0.72 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.64 |
| rank IC x 100 | 0.24 | 0.43 |
| IC t-stat | 1.24 | 1.62 |
| P&L t-stat, gross, unsmoothed | 1.74 | 2.01 |
| Sharpe, gross, best-net half-life | 0.75 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | -0.04 |
| best-net half-life | 60 | 20 |
| style R² | 0.20 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.75 | **0.72** | 0.13 | -0.03 | 0.11 |
| unsmoothed (h0) | 0.55 | 0.58 | -0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.09 | -0.01 | 0.07 | -0.02 | 0.26 | 0.06 | 0.27 | 0.02 | -0.19 | -0.29 | -0.27 | -0.27 | 0.18 | 0.20 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.42 | 0.55 | -4.85% | 5.35% | 42.5% |
| 2 | -2.29 | -0.05 | -4.07% | 3.78% | 30.0% |
| 5 | -0.79 | 0.21 | -1.60% | 1.78% | 14.1% |
| 10 | -0.23 | 0.52 | -0.47% | 1.27% | 10.1% |
| 20 | 0.09 | 0.69 | 0.19% | 0.93% | 7.4% |
| 40 | 0.23 | 0.74 | 0.44% | 0.70% | 5.6% |
| 60 | 0.28 | 0.75 | 0.51% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.10 | -0.18 | -0.10 | 0.08 | -0.03 | -0.01 | 0.02 | 0.16 | 0.22 | -0.03 | -0.06 | 0.29 | -0.36 | 0.21 | 0.25 | -0.26 | -0.01 | 0.14 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | -0.08 | -1.00 | 0.72 | -7.03 | -0.08 | -1.00 |
| 2013 | 0.37 | 1.26 | 0.49 | 0.48 | -8.16 | 1.26 | 0.49 |
| 2014 | 0.10 | 1.51 | 0.84 | 0.42 | -9.02 | 1.51 | 0.84 |
| 2015 | 2.08 | 1.72 | 1.39 | 2.80 | -2.24 | 1.72 | 1.39 |
| 2016 | -0.33 | -1.08 | -1.36 | -0.12 | -3.54 | -1.08 | -1.36 |
| 2017 | -0.38 | 1.15 | 0.59 | -1.21 | -7.58 | 1.15 | 0.59 |
| 2018 | -0.26 | 1.30 | 0.63 | -0.62 | -8.20 | 1.30 | 0.63 |
| 2019 | -0.09 | 0.60 | 0.13 | -0.25 | -5.08 | 0.60 | 0.13 |
| 2020 | 0.48 | 1.98 | 1.63 | 1.40 | -1.43 | 1.98 | 1.63 |
| 2021 | -0.03 | 0.06 | -0.55 | 0.51 | -4.74 | 0.06 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.75

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.34% against 1.37%).
- Against the market: long side 1.19% a year (Sharpe 1.00), short side 0.17% (Sharpe 0.13; positive = its names lagged the market); long share 88%. Raw: long 9.06%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.32% | 0.29 | 0.30 |
| mid | 25% | 0.34% | 0.33 | 0.33 |
| high | 52% | 0.71% | 0.64 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.048% | -3.5% | 378 |
| SM@2004-01-02 | SM | -0.045% | -3.3% | 2303 |
| TROX@2012-06-18 | TROX | 0.044% | 3.2% | 1332 |
| LPI@2011-12-15 | LPI | 0.042% | 3.1% | 1277 |
| ALGN@2004-01-02 | ALGN | 0.041% | 3.0% | 2517 |
| NTLA@2016-05-06 | NTLA | 0.040% | 3.0% | 729 |
| KEM@2010-06-22 |  | 0.040% | 2.9% | 794 |
| MCRI@2004-01-02 | MCRI | 0.040% | 2.9% | 440 |
| CLF@2004-01-02 | CLF | 0.039% | 2.8% | 2219 |
| APPY@2007-08-28 | RIOT | 0.037% | 2.7% | 247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00543 | 76.3% | 0.4143% | 3.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00989 | 37.8% | 0.3735% | 2.7% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.00806 | -30.0% | -0.2419% | -1.8% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00899 | 26.4% | 0.2374% | 1.7% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01136 | -19.7% | 0.2239% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00145 | 145.0% | 0.2104% | 1.5% |  |
| 2020-08-24 | NBR@2004-01-02 | NBR | 0.01155 | 17.8% | 0.2054% | 1.5% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.00938 | 21.9% | 0.2050% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00210 | 95.2% | -0.2000% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1987% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.59% against 0.56%).
- Against the market: long side 0.11% a year (Sharpe 0.15), short side 0.45% (Sharpe 0.76; positive = its names lagged the market); long share 20%. Raw: long 1.48%, short -0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.05% | 0.12 | 0.07 |
| mid | 39% | 0.22% | 0.48 | 0.08 |
| high | 52% | 0.29% | 0.49 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.028% | -4.9% | 539 |
| NVAX@2004-01-02 | NVAX | -0.020% | -3.6% | 233 |
| TCBI@2004-01-02 | TCBI | 0.016% | 2.9% | 589 |
| DRQ@2004-01-02 | DRQ | 0.016% | 2.9% | 589 |
| PENN@2004-01-02 | PENN | 0.015% | 2.8% | 589 |
| NOI@2004-01-02 | NOV | 0.015% | 2.7% | 589 |
| UCO@2004-01-02 | AROC | 0.014% | 2.5% | 470 |
| CMTL@2004-01-02 | CMTL | 0.014% | 2.5% | 589 |
| PCR@2004-01-02 | TPC | 0.014% | 2.4% | 589 |
| BOKF@2004-01-02 | BOKF | 0.013% | 2.4% | 589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00111 | 98.0% | -0.1087% | -1.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00120 | -84.5% | -0.1018% | -1.8% | yes |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00155 | -61.3% | -0.0951% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00092 | 99.8% | 0.0916% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00052 | 151.2% | 0.0793% | 1.4% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00109 | 71.9% | 0.0781% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00060 | 108.0% | -0.0644% | -1.1% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00124 | 50.9% | -0.0633% | -1.1% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00168 | 37.3% | 0.0626% | 1.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00103 | 58.7% | -0.0605% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.41 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **25,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
