# r2_ma15_overnight_macro_gap__fin_mkt

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the DUR, CRD and USD terms with the un-demeaned exposures, market (and style) neutral.

Family MA, catalogue idea MA15; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.84.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.25 |
| residual Sharpe after momentum and reversal | 0.38 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.38 |
| rank IC x 100 | 0.06 | 0.03 |
| IC t-stat | 0.42 | 0.15 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.77 |
| Sharpe, gross, best-net half-life | 0.51 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.38** | 0.20 | -0.03 | 0.18 |
| unsmoothed (h0) | 0.37 | 0.35 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.16 | 0.08 | 0.02 | 0.02 | 0.04 | 0.31 | 0.03 | 0.20 | 0.07 | -0.22 | -0.23 | -0.30 | -0.19 | 0.19 | 0.20 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.74 | 0.37 | -14.89% | 15.59% | 123.7% |
| 2 | -3.66 | 0.43 | -9.37% | 10.21% | 81.0% |
| 5 | -2.49 | 0.33 | -6.29% | 6.86% | 54.5% |
| 10 | -1.54 | 0.44 | -3.90% | 4.75% | 37.7% |
| 20 | -0.87 | 0.46 | -2.20% | 3.12% | 24.8% |
| 40 | -0.40 | 0.50 | -1.04% | 2.08% | 16.5% |
| 60 | -0.23 | 0.51 | -0.60% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.04 | -0.01 | -0.02 | -0.04 | 0.06 | -0.01 | 0.03 | 0.10 | 0.06 | 0.00 | 0.16 | -0.05 | -0.01 | -0.13 | 0.18 | -0.01 | 0.21 | -0.11 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.43 | -0.31 | 1.03 | -7.28 | 0.43 | -0.31 |
| 2013 | 0.01 | 0.44 | -0.81 | 0.52 | -10.72 | 0.44 | -0.81 |
| 2014 | 0.64 | 2.74 | 1.86 | 1.50 | -6.11 | 2.74 | 1.86 |
| 2015 | -0.16 | 1.81 | 0.98 | -0.47 | -8.48 | 1.81 | 0.98 |
| 2016 | -0.87 | -0.77 | -1.55 | -0.27 | -5.96 | -0.77 | -1.55 |
| 2017 | -0.89 | -1.78 | -2.99 | -1.54 | -8.00 | -1.78 | -2.99 |
| 2018 | 0.50 | 1.18 | 0.39 | 1.33 | -6.11 | 1.18 | 0.39 |
| 2019 | 0.27 | 0.21 | -0.22 | 0.32 | -5.09 | 0.21 | -0.22 |
| 2020 | 0.42 | 1.49 | 1.19 | 0.56 | -3.21 | 1.49 | 1.19 |
| 2021 | 0.18 | -0.11 | -1.18 | 1.05 | -4.03 | -0.11 | -1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 52% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.22% against 1.36%).
- Against the market: long side 1.08% a year (Sharpe 0.73), short side 0.27% (Sharpe 0.17; positive = its names lagged the market); long share 80%. Raw: long 8.96%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.12% | 0.12 | 0.32 |
| mid | 50% | 0.68% | 0.56 | 0.33 |
| high | 41% | 0.55% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.064% | -4.7% | 1173 |
| STRP@2013-08-01 |  | 0.063% | 4.7% | 248 |
| AR@2013-10-10 | AR | 0.055% | 4.0% | 1150 |
| TLRY@2018-07-19 | TLRY | 0.042% | 3.1% | 291 |
| CLF@2004-01-02 | CLF | -0.041% | -3.0% | 2223 |
| CYH@2004-01-02 | CYH | 0.040% | 2.9% | 1699 |
| NLS@2004-01-02 | NLS | 0.039% | 2.9% | 793 |
| WLL@2004-01-02 | WLL | -0.038% | -2.8% | 2077 |
| GME@2004-01-02 | GME | 0.038% | 2.8% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.036% | -2.7% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00315 | 151.2% | 0.4758% | 3.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.01023 | -41.2% | -0.4215% | -3.1% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01402 | 21.9% | 0.3063% | 2.3% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00723 | 37.8% | 0.2732% | 2.0% |  |
| 2018-02-06 | LTRPA@2014-08-28 | LTRPA | -0.01281 | 20.0% | -0.2561% | -1.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00350 | 71.6% | 0.2504% | 1.8% |  |
| 2021-08-04 | LPI@2011-12-15 | LPI | -0.02266 | -10.8% | 0.2453% | 1.8% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.00793 | 30.8% | 0.2440% | 1.8% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01055 | 22.5% | 0.2378% | 1.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00401 | 55.9% | -0.2240% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.90% against 0.95%).
- Against the market: long side 0.92% a year (Sharpe 0.61), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.80%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.17% | -0.18 | 0.31 |
| mid | 36% | 0.34% | 0.31 | 0.33 |
| high | 82% | 0.78% | 0.60 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | 0.039% | 4.2% | 2496 |
| X@2004-01-02 | X | 0.037% | 3.9% | 2517 |
| AMWD@2004-01-02 | AMWD | -0.035% | -3.7% | 1595 |
| SUM@2015-03-12 | SUM | -0.034% | -3.6% | 1152 |
| GCO@2004-01-02 | GCO | 0.031% | 3.3% | 2517 |
| NBR@2004-01-02 | NBR | 0.029% | 3.1% | 2078 |
| SAVE@2011-05-26 | SAVE | -0.029% | -3.0% | 2097 |
| FLR@2004-01-02 | FLR | 0.029% | 3.0% | 2517 |
| USTR@2004-01-02 |  | 0.028% | 3.0% | 1782 |
| INT@2004-01-02 | INT | 0.028% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2210% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1779% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00121 | 114.4% | 0.1380% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1211% | -1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00094 | 124.5% | 0.1175% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00108 | 103.9% | 0.1125% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00065 | 171.6% | 0.1116% | 1.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00117 | 92.5% | 0.1085% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00090 | 120.1% | 0.1077% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00079 | 130.0% | 0.1022% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.15 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **24,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
