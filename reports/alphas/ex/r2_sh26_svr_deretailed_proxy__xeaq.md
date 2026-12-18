# r2_sh26_svr_deretailed_proxy__xeaq

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, dsv without the earnings-reaction days (the five sessions from each release blanked, in the window and in the Z_63 history; SH4, XS19).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 15% / 2% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.43 |
| residual Sharpe after momentum and reversal | 0.57 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.62 |
| rank IC x 100 | -0.00 | -0.01 |
| IC t-stat | -0.02 | -0.18 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.39 |
| Sharpe, gross, best-net half-life | 0.66 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.57** | 0.04 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.50 | 0.48 | 0.00 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.16 | 0.03 | 0.01 | 0.00 | 0.03 | 0.09 | -0.11 | 0.01 | 0.06 | -0.08 | -0.08 | -0.08 | -0.04 | 0.06 | 0.07 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | 0.50 | -3.22% | 3.54% | 28.1% |
| 2 | -1.90 | 0.41 | -2.03% | 2.22% | 17.6% |
| 5 | -1.10 | 0.41 | -1.19% | 1.37% | 10.9% |
| 10 | -0.71 | 0.52 | -0.80% | 1.13% | 9.0% |
| 20 | -0.47 | 0.56 | -0.55% | 0.95% | 7.6% |
| 40 | -0.19 | 0.65 | -0.24% | 0.84% | 6.7% |
| 60 | -0.09 | 0.66 | -0.12% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.03 | -0.05 | -0.02 | 0.02 | 0.04 | 0.05 | 0.04 | 0.03 | 0.04 | 0.04 | 0.03 | 0.03 | 0.04 | 0.05 | 0.10 | 0.08 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.29 | -1.27 | 0.80 | -3.10 | -0.29 | -1.27 |
| 2013 | 0.26 | 0.88 | -0.01 | 1.49 | -2.92 | 0.88 | -0.01 |
| 2014 | 0.47 | 2.62 | 1.78 | 2.46 | -1.24 | 2.62 | 1.78 |
| 2015 | 0.37 | 0.71 | -0.18 | 1.35 | -2.18 | 0.71 | -0.18 |
| 2016 | -0.20 | -0.55 | -1.37 | 0.06 | -3.37 | -0.55 | -1.37 |
| 2017 | 0.11 | 0.91 | -0.01 | 1.16 | -2.70 | 0.91 | -0.01 |
| 2018 | -0.31 | 0.67 | -0.16 | 0.21 | -3.29 | 0.67 | -0.16 |
| 2019 | -0.34 | 0.28 | -0.47 | -2.17 | -5.34 | 0.28 | -0.47 |
| 2020 | 0.09 | 1.29 | 0.81 | 1.25 | -1.04 | 1.29 | 0.81 |
| 2021 | -0.23 | -0.03 | -0.65 | -1.21 | -4.33 | -0.03 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 15% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.06% against 0.92%).
- Against the market: long side 0.94% a year (Sharpe 0.99), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.79%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.17% | -0.19 | 0.33 |
| mid | 67% | 0.62% | 0.69 | 0.33 |
| high | 51% | 0.47% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.081% | 8.8% | 2241 |
| MRTX@2013-07-15 | MRTX | -0.063% | -6.8% | 1029 |
| NVAX@2004-01-02 | NVAX | 0.054% | 5.8% | 858 |
| ZGNX@2010-11-23 | ZGNX | -0.047% | -5.1% | 1530 |
| CLR@2007-05-15 | CLR | -0.044% | -4.8% | 2517 |
| NBR@2004-01-02 | NBR | 0.043% | 4.7% | 2037 |
| ACAD@2004-05-27 | ACAD | -0.042% | -4.6% | 2201 |
| TWST@2018-10-31 | TWST | 0.037% | 4.1% | 425 |
| PARR@2014-07-22 | PARR | -0.037% | -4.1% | 549 |
| AGIO@2013-07-24 | AGIO | 0.037% | 4.0% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3667% | -4.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00496 | 64.4% | -0.3195% | -3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00252 | 103.9% | 0.2623% | 2.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00241 | 95.9% | -0.2309% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00152 | 145.0% | -0.2204% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2067% | -2.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00221 | 92.4% | -0.2045% | -2.2% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00430 | 47.1% | -0.2028% | -2.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00211 | 86.9% | -0.1834% | -2.0% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | 0.00377 | 48.2% | 0.1814% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 0.78% against 0.57%).
- Against the market: long side 0.61% a year (Sharpe 0.74), short side -0.06% (Sharpe -0.07; positive = its names lagged the market); long share 110%. Raw: long 8.49%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.01% | 0.01 | 0.33 |
| mid | 52% | 0.30% | 0.40 | 0.33 |
| high | 46% | 0.26% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.050% | -8.8% | 1338 |
| HP@2004-01-02 | HP | 0.043% | 7.6% | 2197 |
| MGNX@2013-10-10 | MGNX | -0.043% | -7.6% | 1482 |
| FOSL@2004-01-02 | FOSL | 0.041% | 7.3% | 1853 |
| YELL@2004-01-02 | YRCW | -0.038% | -6.7% | 1174 |
| IIVI@2004-01-02 | IIVI | 0.032% | 5.6% | 2197 |
| ICPT@2012-10-11 | ICPT | 0.032% | 5.6% | 1719 |
| SNTA@2007-02-06 | MDGL | -0.031% | -5.4% | 1034 |
| ZONA@2004-01-02 | RPRX | 0.031% | 5.4% | 550 |
| LXU@2004-01-02 | LXU | -0.029% | -5.1% | 1400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00143 | 230.9% | -0.3302% | -5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00111 | 193.5% | -0.2152% | -3.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00178 | 112.2% | -0.1997% | -3.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00162 | 114.4% | 0.1850% | 3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00108 | 146.0% | -0.1583% | -2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1404% | -2.5% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00239 | 57.2% | -0.1369% | -2.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00111 | 119.6% | -0.1322% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1273% | -2.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00229 | -54.0% | -0.1238% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.07 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **64,325**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
