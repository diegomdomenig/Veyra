# r2_sh60_ftd_persistence__large

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; traded in the more liquid half only (mirror).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4569% / 15% / -2094% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | -0.0095 / -4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.24 |
| residual Sharpe after momentum and reversal | 0.07 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.08 |
| rank IC x 100 | 0.29 | 0.48 |
| IC t-stat | 3.60 | 3.34 |
| P&L t-stat, gross, unsmoothed | -1.09 | -0.68 |
| Sharpe, gross, best-net half-life | 0.01 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.07** | -0.06 | -0.00 | 0.02 |
| unsmoothed (h0) | -0.37 | -0.45 | -0.02 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.38 | 0.11 | -0.02 | -0.46 | -0.14 | -0.04 | -0.03 | 0.13 | 0.07 | 0.12 | 0.27 | 0.14 | -0.17 | 0.35 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.37 | -1.74% | 0.82% | 6.5% |
| 2 | -0.83 | -0.31 | -1.49% | 0.69% | 5.5% |
| 5 | -0.75 | -0.29 | -1.37% | 0.60% | 4.7% |
| 10 | -0.66 | -0.25 | -1.24% | 0.53% | 4.2% |
| 20 | -0.53 | -0.17 | -1.03% | 0.46% | 3.6% |
| 40 | -0.37 | -0.05 | -0.75% | 0.39% | 3.1% |
| 60 | -0.28 | 0.01 | -0.59% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 | 0.29 | 0.29 | 0.32 | 0.31 | 0.29 | 0.29 | 0.29 | 0.28 | 0.28 | 0.29 | 0.30 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -0.05 | -0.38 | -0.00 | -0.60 | -0.05 | -0.38 |
| 2013 | -0.04 | -2.43 | -2.83 | -1.08 | -1.92 | -2.43 | -2.83 |
| 2014 | 0.67 | 2.10 | 1.77 | 1.51 | 0.87 | 2.10 | 1.77 |
| 2015 | 0.34 | 2.14 | 1.73 | 1.42 | 0.66 | 2.14 | 1.73 |
| 2016 | 0.10 | 1.24 | 0.89 | -0.07 | -0.73 | 1.24 | 0.89 |
| 2017 | 0.41 | 1.06 | 0.71 | 0.67 | 0.03 | 1.06 | 0.71 |
| 2018 | -0.09 | -2.32 | -2.71 | -0.76 | -1.57 | -2.32 | -2.71 |
| 2019 | 0.32 | 0.43 | 0.13 | -0.47 | -1.12 | 0.43 | 0.13 |
| 2020 | 0.17 | -2.06 | -2.31 | -2.24 | -2.70 | -2.06 | -2.31 |
| 2021 | 0.72 | 0.65 | 0.45 | -1.13 | -1.56 | 0.65 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -4569% of the gross P&L (15% of the absolute contributions); top 10 names: -2094%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.03%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 84%. Raw: long 7.88%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -274% | -0.08% | -0.43 | 0.01 |
| mid | 4236% | 1.25% | 0.73 | 0.39 |
| high | -3862% | -1.14% | -0.59 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.246% | -836.7% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.090% | 305.5% | 1950 |
| W@2014-10-02 | W | -0.082% | -278.9% | 1573 |
| AMD@2004-01-02 | AMD | -0.080% | -273.2% | 1531 |
| TTD@2016-09-21 | TTD | -0.080% | -272.0% | 1069 |
| SQ@2015-11-19 | SQ | -0.074% | -253.0% | 1278 |
| LCC@2005-09-27 | AAL | -0.073% | -247.5% | 2516 |
| Z@2011-07-20 | Z | -0.072% | -244.8% | 2390 |
| GPRO@2014-06-26 | GPRO | 0.069% | 236.3% | 1242 |
| SNAP@2017-03-02 | SNAP | -0.067% | -229.3% | 966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00297 | 295.4% | 0.8783% | 299.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00378 | 68.7% | 0.2598% | 88.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00279 | 87.0% | -0.2425% | -82.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00267 | 74.3% | 0.1986% | 67.6% |  |
| 2020-03-19 | CZR@2012-02-08 | CZR | -0.00415 | 42.6% | -0.1767% | -60.2% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00421 | 37.8% | 0.1589% | 54.1% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00278 | 56.7% | -0.1575% | -53.6% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00318 | -49.4% | 0.1571% | 53.5% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.00335 | 45.5% | -0.1524% | -51.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00294 | -50.5% | 0.1485% | 50.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 202% of the gross P&L (12% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.69% against -0.67%).
- Against the market: long side -0.34% a year (Sharpe -0.19), short side -0.38% (Sharpe -0.17; positive = its names lagged the market); long share 48%. Raw: long 7.53%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | -0.00% | -0.47 | 0.00 |
| mid | -67% | 0.45% | 0.29 | 0.38 |
| high | 167% | -1.12% | -0.67 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.165% | 24.4% | 2517 |
| W@2014-10-02 | W | -0.070% | 10.4% | 1573 |
| CVNA@2017-04-28 | CVNA | -0.068% | 10.1% | 889 |
| AVII@2004-01-02 | SRPT | -0.065% | 9.7% | 2232 |
| NVAX@2004-01-02 | NVAX | -0.063% | 9.3% | 906 |
| LNG@2004-01-02 | LNG | -0.060% | 8.9% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.060% | 8.9% | 524 |
| SQ@2015-11-19 | SQ | -0.054% | 8.0% | 1278 |
| DK@2006-05-04 | DK | -0.050% | 7.4% | 1226 |
| PBYI@2012-10-19 | PBYI | 0.050% | -7.3% | 1310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00271 | 295.4% | 0.7992% | -11.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00201 | 112.2% | 0.2254% | -3.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00208 | 108.0% | 0.2247% | -3.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00245 | -86.4% | -0.2117% | 3.1% | yes |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00272 | 76.6% | 0.2086% | -3.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00195 | 99.8% | -0.1944% | 2.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00219 | -84.5% | -0.1851% | 2.7% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00189 | 97.6% | -0.1843% | 2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00240 | 74.6% | 0.1788% | -2.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00238 | 68.7% | 0.1637% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.05 | 0.20 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **72,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
