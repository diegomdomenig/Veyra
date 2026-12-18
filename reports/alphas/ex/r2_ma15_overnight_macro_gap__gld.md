# r2_ma15_overnight_macro_gap__gld

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the GLD term alone (joint exposure), orthogonal to e_on.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.53 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.35 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 12% / 23% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.86 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.62 |
| Sharpe, net, traded one session later | -1.48 |
| Sharpe, net of the cost model ($100M) | -3.50 |
| annual return, net of 5 bps | -2.52% |
| daily turnover | 14.2% |
| cost-model cost a year | 4.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | -0.10 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.57 | -0.46 |
| residual Sharpe after momentum and reversal | -0.53 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | -0.14 |
| rank IC x 100 | -0.15 | -0.14 |
| IC t-stat | -1.86 | -1.56 |
| P&L t-stat, gross, unsmoothed | -1.84 | -1.50 |
| Sharpe, gross, best-net half-life | -0.31 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.62 | -1.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.31 | **-0.53** | 0.09 | 0.05 | 0.09 |
| unsmoothed (h0) | -0.57 | -0.64 | 0.06 | -0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.23 | 0.00 | -0.04 | 0.11 | 0.25 | -0.14 | 0.16 | -0.01 | -0.14 | -0.14 | -0.17 | -0.07 | 0.20 | 0.16 | -1.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.04 | -0.57 | -13.84% | 12.70% | 100.8% |
| 2 | -5.65 | -0.77 | -9.95% | 8.46% | 67.2% |
| 5 | -4.42 | -0.78 | -7.48% | 6.01% | 47.7% |
| 10 | -3.55 | -0.64 | -6.09% | 4.79% | 38.0% |
| 20 | -2.75 | -0.51 | -4.48% | 3.42% | 27.1% |
| 40 | -2.01 | -0.42 | -3.19% | 2.29% | 18.2% |
| 60 | -1.62 | -0.31 | -2.52% | 1.79% | 14.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.05 | -0.03 | 0.04 | 0.00 | -0.01 | 0.01 | 0.02 | -0.12 | 0.04 | 0.00 | -0.02 | 0.02 | -0.00 | -0.10 | 0.11 | -0.15 | 0.04 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.30 | -1.84 | 1.52 | -9.52 | 0.30 | -1.84 |
| 2013 | -0.08 | 1.52 | -0.17 | 0.26 | -10.49 | 1.52 | -0.17 |
| 2014 | -0.20 | -1.90 | -4.38 | -1.04 | -12.01 | -1.90 | -4.38 |
| 2015 | -0.22 | 0.22 | -2.02 | -0.79 | -9.88 | 0.22 | -2.02 |
| 2016 | 0.09 | -0.33 | -1.74 | -0.01 | -9.01 | -0.33 | -1.74 |
| 2017 | -0.35 | -1.90 | -3.50 | -0.82 | -8.90 | -1.90 | -3.50 |
| 2018 | -0.26 | -0.01 | -1.60 | -1.77 | -12.04 | -0.01 | -1.60 |
| 2019 | -0.29 | 0.18 | -0.62 | -2.04 | -10.56 | 0.18 | -0.62 |
| 2020 | 0.01 | 0.09 | -0.28 | 0.04 | -3.92 | 0.09 | -0.28 |
| 2021 | -0.50 | -0.92 | -1.96 | -1.74 | -6.97 | -0.92 | -1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.31

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.53% against -0.48%).
- Against the market: long side 0.12% a year (Sharpe 0.12), short side -0.61% (Sharpe -0.48; positive = its names lagged the market); long share -24%. Raw: long 7.99%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | -0.49% | -0.55 | 0.31 |
| mid | -40% | 0.19% | 0.25 | 0.32 |
| high | 39% | -0.19% | -0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.051% | -10.6% | 1948 |
| LPI@2011-12-15 | LPI | -0.048% | 10.0% | 1281 |
| ALEC@2019-02-07 | ALEC | 0.048% | -9.9% | 144 |
| SPWRA@2008-09-30 | SPWR | 0.041% | -8.7% | 2331 |
| NTLA@2016-05-06 | NTLA | -0.039% | 8.1% | 732 |
| GME@2004-01-02 | GME | -0.038% | 7.9% | 2285 |
| SIG@2004-11-16 | SIG | -0.032% | 6.8% | 2517 |
| CHUY@2012-07-24 | CHUY | -0.032% | 6.7% | 1803 |
| MRO@2004-01-02 | MRO | -0.030% | 6.3% | 2454 |
| ACMR@2017-11-03 | ACMR | -0.030% | 6.2% | 144 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-05 | CHUY@2012-07-24 | CHUY | 0.01478 | -31.5% | -0.4650% | 9.7% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.02377 | 18.4% | -0.4372% | 9.1% |  |
| 2012-11-02 | CATM@2007-12-11 | CATM | 0.02161 | -11.1% | -0.2409% | 5.0% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00649 | 30.7% | 0.1992% | -4.2% |  |
| 2014-05-07 | GRPN@2011-11-04 | GRPN | 0.00943 | -20.7% | -0.1950% | 4.1% |  |
| 2021-06-17 | ACMR@2017-11-03 | ACMR | -0.01413 | 13.4% | -0.1888% | 3.9% |  |
| 2012-02-03 | STRI@2009-11-06 | STRI | 0.00918 | -20.1% | -0.1844% | 3.9% |  |
| 2021-12-09 | NET@2019-09-13 | NET | 0.02883 | -6.4% | -0.1840% | 3.8% |  |
| 2017-08-03 | CZN@2004-01-02 | FTR | -0.01233 | -14.7% | 0.1816% | -3.8% |  |
| 2021-06-14 | ALEC@2019-02-07 | ALEC | 0.02227 | 8.0% | 0.1782% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.57

- Top 1% of name-days: 16% of the gross P&L (10% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -0.87% against -0.89%).
- Against the market: long side 0.05% a year (Sharpe 0.04), short side -0.93% (Sharpe -0.79; positive = its names lagged the market); long share -5%. Raw: long 7.93%, short -8.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.15% | -0.18 | 0.30 |
| mid | 32% | -0.28% | -0.36 | 0.32 |
| high | 51% | -0.45% | -0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.046% | -5.1% | 2391 |
| ETSY@2015-04-16 | ETSY | -0.027% | 3.0% | 1131 |
| KFY@2004-01-02 | KFY | -0.026% | 2.9% | 2517 |
| LCC@2005-09-27 | AAL | 0.023% | -2.6% | 2516 |
| MRC@2012-04-12 | MRC | 0.023% | -2.6% | 1445 |
| FCX@2004-01-02 | FCX | -0.022% | 2.5% | 2497 |
| WAL@2005-06-30 | WAL | -0.022% | 2.5% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.022% | -2.4% | 2331 |
| SJI@2004-01-02 | SJI | 0.021% | -2.4% | 2517 |
| UBSI@2004-01-02 | UBSI | 0.021% | -2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1740% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00104 | 112.2% | 0.1169% | -1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00102 | 108.0% | -0.1102% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00083 | 130.0% | 0.1079% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00062 | 172.2% | 0.1065% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00075 | 134.8% | 0.1016% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00099 | 97.6% | 0.0964% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00103 | 92.7% | -0.0953% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00103 | 87.0% | 0.0898% | -1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00090 | 98.0% | 0.0883% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.18 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **23,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
