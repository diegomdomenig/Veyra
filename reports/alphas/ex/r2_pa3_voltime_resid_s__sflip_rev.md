# r2_pa3_voltime_resid_s__sflip_rev

Control for __sflip: the mirror in the less liquid half, trading time in the more liquid half.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.19 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.50 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.94 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.39 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.18 | 1.20 |
| residual Sharpe after momentum and reversal | 1.19 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.49 |
| rank IC x 100 | 0.15 | 0.17 |
| IC t-stat | 2.10 | 2.20 |
| P&L t-stat, gross, unsmoothed | 2.94 | 3.01 |
| Sharpe, gross, best-net half-life | 1.29 | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.40 |
| best-net half-life | 10 | 10 |
| style R² | 0.19 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.40 | **1.19** | -0.01 | 0.19 | 0.24 |
| unsmoothed (h0) | 1.18 | 0.90 | -0.00 | 0.24 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | -0.05 | -0.05 | 0.02 | 0.12 | -0.10 | -0.33 | 0.02 | -0.17 | 0.09 | 0.16 | 0.11 | 0.12 | -0.03 | 0.19 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 1.18 | -2.47% | 4.06% | 32.3% |
| 2 | -0.09 | 1.40 | -0.13% | 1.90% | 15.1% |
| 5 | 0.21 | 1.39 | 0.29% | 1.38% | 10.9% |
| 10 | 0.29 | 1.29 | 0.40% | 1.14% | 9.0% |
| 20 | 0.25 | 1.09 | 0.37% | 0.97% | 7.7% |
| 40 | 0.16 | 0.85 | 0.26% | 0.85% | 6.7% |
| 60 | 0.11 | 0.72 | 0.19% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.20 | 0.18 | 0.18 | 0.16 | 0.15 | 0.16 | 0.12 | 0.13 | 0.13 | 0.11 | 0.08 | 0.05 | 0.06 | 0.05 | 0.06 | 0.01 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.44 | -0.53 | 1.64 | -2.47 | 1.73 | 0.61 |
| 2013 | 0.34 | 1.66 | -0.85 | 1.76 | -3.06 | 1.10 | -0.55 |
| 2014 | 0.17 | 0.56 | -1.39 | 0.53 | -3.21 | -0.68 | -1.86 |
| 2015 | 0.10 | 1.55 | -0.39 | 1.49 | -2.44 | 0.36 | -0.83 |
| 2016 | -0.02 | 0.51 | -1.16 | 0.07 | -3.25 | 0.86 | -0.28 |
| 2017 | 0.35 | 1.82 | -0.27 | 1.42 | -2.82 | 2.79 | 1.49 |
| 2018 | 0.25 | 1.62 | -0.07 | 2.06 | -1.27 | 0.52 | -0.57 |
| 2019 | -0.37 | -0.37 | -2.30 | -0.67 | -4.44 | 0.94 | -0.23 |
| 2020 | 0.38 | 2.18 | 1.40 | 1.86 | 0.55 | 2.09 | 1.51 |
| 2021 | 0.17 | 2.72 | 1.41 | 1.87 | -0.64 | 2.66 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.40

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 2.11% against 2.02%).
- Against the market: long side 0.91% a year (Sharpe 1.18), short side 1.11% (Sharpe 1.40; positive = its names lagged the market); long share 45%. Raw: long 8.79%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.63% | 0.68 | 0.34 |
| mid | 32% | 0.65% | 0.83 | 0.33 |
| high | 37% | 0.74% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.035% | 1.7% | 2054 |
| LL@2007-11-09 | LL | 0.032% | 1.6% | 2047 |
| KMRT@2004-01-02 | SHLD | -0.026% | -1.3% | 1478 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.3% | 1616 |
| CSIQ@2006-11-09 | CSIQ | 0.026% | 1.3% | 2142 |
| GME@2004-01-02 | GME | 0.026% | 1.3% | 2285 |
| ASGN@2004-01-02 | ASGN | -0.025% | -1.3% | 2407 |
| TLRY@2018-07-19 | TLRY | 0.025% | 1.2% | 588 |
| TK@2004-01-02 | TK | -0.025% | -1.2% | 1738 |
| SCSS@2004-01-02 | SNBR | 0.025% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2412% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1945% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1296% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00088 | 146.0% | -0.1290% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00112 | 114.4% | -0.1279% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1248% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00078 | 151.2% | 0.1187% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00101 | 112.2% | -0.1134% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1106% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1064% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 1.96% against 1.85%).
- Against the market: long side 0.85% a year (Sharpe 1.03), short side 1.00% (Sharpe 1.17; positive = its names lagged the market); long share 46%. Raw: long 8.73%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.67% | 0.73 | 0.34 |
| mid | 24% | 0.45% | 0.55 | 0.34 |
| high | 40% | 0.73% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 2.1% | 2036 |
| TK@2004-01-02 | TK | -0.030% | -1.6% | 1708 |
| LL@2007-11-09 | LL | 0.029% | 1.6% | 2025 |
| VECO@2004-01-02 | VECO | 0.027% | 1.5% | 2491 |
| TEX@2004-01-02 | TEX | 0.025% | 1.4% | 2474 |
| ASGN@2004-01-02 | ASGN | -0.025% | -1.4% | 2380 |
| KMRT@2004-01-02 | SHLD | -0.025% | -1.3% | 1451 |
| TGI@2004-01-02 | TGI | 0.025% | 1.3% | 2459 |
| BOOT@2014-10-30 | BOOT | -0.024% | -1.3% | 1453 |
| HRTX@2014-01-23 | HRTX | 0.023% | 1.3% | 1594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2235% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1743% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1376% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1285% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1261% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00082 | 151.2% | 0.1237% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1221% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1214% | 0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00106 | 114.4% | -0.1210% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1185% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.01 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **10,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
