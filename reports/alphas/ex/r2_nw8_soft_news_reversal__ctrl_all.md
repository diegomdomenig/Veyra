# r2_nw8_soft_news_reversal__ctrl_all

Control (plain reversal): the main's score on every name with |z[k]| >= 1, news or not.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.66 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.00 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 1.16% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.71 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.57 | 0.38 |
| residual Sharpe after momentum and reversal | 0.66 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.75 |
| rank IC x 100 | 0.15 | 0.23 |
| IC t-stat | 1.23 | 1.56 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.22 |
| Sharpe, gross, best-net half-life | 0.77 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.96 | **0.66** | -0.09 | 0.78 | 0.76 |
| unsmoothed (h0) | 0.57 | -0.14 | -0.01 | 0.69 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.02 | -0.11 | 0.07 | 0.24 | -0.40 | -0.57 | -0.10 | -0.30 | 0.20 | 0.31 | 0.23 | 0.22 | -0.05 | 0.63 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.63 | 0.57 | -8.19% | 9.73% | 77.2% |
| 2 | -0.69 | 0.94 | -2.31% | 5.23% | 41.5% |
| 5 | -0.17 | 0.96 | -0.57% | 3.55% | 28.2% |
| 10 | 0.08 | 0.94 | 0.27% | 2.58% | 20.5% |
| 20 | 0.14 | 0.77 | 0.45% | 1.88% | 14.9% |
| 40 | 0.00 | 0.47 | 0.00% | 1.40% | 11.1% |
| 60 | -0.10 | 0.30 | -0.37% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.22 | 0.21 | 0.01 | 0.04 | 0.05 | -0.01 | 0.03 | -0.05 | 0.00 | 0.12 | 0.18 | 0.02 | -0.12 | -0.03 | 0.11 | 0.15 | 0.18 | 0.07 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 2.01 | -0.31 | 3.28 | -2.93 | 1.93 | 0.97 |
| 2013 | 0.11 | 0.24 | -2.34 | -0.02 | -6.74 | -0.37 | -1.54 |
| 2014 | -0.08 | -0.40 | -2.03 | -2.18 | -6.95 | -0.74 | -1.51 |
| 2015 | -0.10 | -0.35 | -1.88 | -0.02 | -4.32 | -0.76 | -1.44 |
| 2016 | -0.28 | 0.65 | -1.08 | -0.62 | -5.01 | 1.26 | 0.34 |
| 2017 | 0.31 | 1.28 | -0.70 | 0.86 | -4.38 | 0.85 | -0.10 |
| 2018 | 0.50 | 1.75 | -0.39 | 2.10 | -3.05 | 0.44 | -0.54 |
| 2019 | -0.29 | 1.17 | -0.59 | -0.20 | -4.93 | 1.97 | 1.10 |
| 2020 | 0.62 | 1.91 | 1.44 | 1.81 | 0.38 | 1.60 | 1.30 |
| 2021 | 0.05 | 1.45 | 0.35 | 0.12 | -2.51 | 1.31 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.96

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.27% against 3.23%).
- Against the market: long side 1.76% a year (Sharpe 0.92), short side 1.48% (Sharpe 0.91; positive = its names lagged the market); long share 54%. Raw: long 9.63%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.94% | 0.77 | 0.33 |
| mid | 39% | 1.25% | 0.91 | 0.34 |
| high | 32% | 1.05% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.045% | -1.4% | 1340 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 0.9% | 2324 |
| OSTK@2004-01-02 | OSTK | -0.028% | -0.9% | 2181 |
| BAS@2005-12-09 | BAS | 0.026% | 0.8% | 1383 |
| VECO@2004-01-02 | VECO | 0.026% | 0.8% | 2517 |
| BTE@2006-03-27 | BTE | -0.026% | -0.8% | 982 |
| FARO@2004-01-02 | FARO | 0.025% | 0.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.8% | 901 |
| FLXN@2014-02-12 |  | 0.025% | 0.8% | 1237 |
| CHRS@2014-11-06 | CHRS | 0.025% | 0.8% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00238 | 95.2% | -0.2270% | -0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00172 | 112.4% | -0.1939% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00155 | 121.7% | 0.1885% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1748% | 0.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00204 | -82.8% | 0.1693% | 0.5% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00191 | 87.0% | 0.1662% | 0.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00193 | 85.3% | -0.1644% | -0.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00211 | -75.9% | 0.1598% | 0.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00225 | -62.2% | -0.1400% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00144 | 95.1% | -0.1367% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.74% against 1.79%).
- Against the market: long side 0.99% a year (Sharpe 0.56), short side 0.80% (Sharpe 0.48; positive = its names lagged the market); long share 55%. Raw: long 8.86%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.75% | 0.58 | 0.34 |
| mid | 37% | 0.67% | 0.47 | 0.33 |
| high | 21% | 0.37% | 0.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.048% | 2.7% | 373 |
| GCO@2004-01-02 | GCO | 0.044% | 2.5% | 1522 |
| BAS@2005-12-09 | BAS | 0.041% | 2.3% | 993 |
| AMC@2013-12-18 | AMC | -0.039% | -2.2% | 1077 |
| CTRN@2005-05-18 | CTRN | -0.037% | -2.1% | 1694 |
| OSTK@2004-01-02 | OSTK | -0.036% | -2.0% | 1422 |
| HOLI@2008-08-01 | HOLI | 0.036% | 2.0% | 1659 |
| CSTM@2013-05-23 | CSTM | 0.034% | 1.9% | 1169 |
| PCRX@2011-02-03 | PCRX | -0.033% | -1.9% | 1568 |
| ASPS@2009-08-10 | ASPS | -0.033% | -1.9% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00306 | 95.2% | -0.2910% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00146 | 193.5% | 0.2825% | 1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00273 | 85.3% | -0.2326% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2252% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00175 | 121.7% | 0.2134% | 1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00222 | -87.3% | -0.1937% | -1.1% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1932% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00156 | 119.6% | 0.1868% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1772% | 1.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00220 | 77.5% | 0.1704% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.08 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **64,017**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
