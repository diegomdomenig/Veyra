# r2_ps62_weekly_lag_cont__bot

Main within the less liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.21 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1242% / 16% / 254% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 10.4% |
| cost-model cost a year | 5.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.20% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.13 |
| residual Sharpe after momentum and reversal | -0.21 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.02 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 1.49 | 1.21 |
| P&L t-stat, gross, unsmoothed | -0.45 | -0.40 |
| Sharpe, gross, best-net half-life | 0.05 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **-0.21** | 0.71 | -0.18 | 0.68 |
| unsmoothed (h0) | -0.16 | 0.14 | 0.08 | -0.27 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.25 | 0.05 | 0.05 | -0.01 | -0.14 | 0.74 | 0.14 | 0.26 | 0.30 | -0.29 | -0.34 | -0.23 | -0.26 | 0.18 | 0.68 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.50 | -0.16 | -17.69% | 17.07% | 135.5% |
| 2 | -3.38 | -0.33 | -10.04% | 8.81% | 69.9% |
| 5 | -2.13 | -0.51 | -6.66% | 4.81% | 38.2% |
| 10 | -1.49 | -0.47 | -4.91% | 3.11% | 24.7% |
| 20 | -0.95 | -0.28 | -3.38% | 2.12% | 16.9% |
| 40 | -0.53 | -0.06 | -2.03% | 1.53% | 12.2% |
| 60 | -0.34 | 0.05 | -1.36% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.15 | 0.05 | -0.01 | -0.15 | 0.06 | 0.08 | 0.14 | -0.01 | -0.18 | -0.01 | 0.06 | 0.17 | 0.10 | -0.09 | -0.03 | -0.02 | 0.20 | 0.16 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | -1.27 | -1.82 | 1.17 | -9.81 | -1.27 | -1.82 |
| 2013 | 0.21 | 1.00 | 0.36 | 1.40 | -10.64 | 1.00 | 0.36 |
| 2014 | -0.25 | 0.52 | 0.04 | -0.86 | -10.72 | 0.52 | 0.04 |
| 2015 | 0.43 | 1.31 | 0.99 | 0.54 | -7.11 | 1.31 | 0.99 |
| 2016 | 0.06 | -1.35 | -1.88 | -0.11 | -7.72 | -1.35 | -1.88 |
| 2017 | -0.05 | -0.34 | -0.87 | 0.42 | -8.29 | -0.34 | -0.87 |
| 2018 | 0.04 | 1.06 | 0.59 | -0.74 | -9.92 | 1.06 | 0.59 |
| 2019 | -0.12 | -0.71 | -1.16 | -0.59 | -9.22 | -0.71 | -1.16 |
| 2020 | 0.28 | -0.14 | -0.36 | -1.07 | -5.05 | -0.14 | -0.36 |
| 2021 | 0.21 | 0.23 | -0.14 | -0.22 | -6.71 | 0.23 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -1242% of the gross P&L (16% of the absolute contributions); top 10 names: 254%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.16% against 0.20%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side -0.20% (Sharpe -0.07; positive = its names lagged the market); long share 196%. Raw: long 8.27%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -124% | -0.25% | -0.10 | 0.61 |
| mid | 106% | 0.21% | 0.11 | 0.37 |
| high | 118% | 0.24% | 1.01 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.131% | 65.3% | 2013 |
| TROX@2012-06-18 | TROX | 0.058% | 28.7% | 1655 |
| STRP@2013-08-01 |  | 0.057% | 28.3% | 564 |
| EDMC@2009-10-02 | EDMC | 0.056% | 28.1% | 147 |
| MGNX@2013-10-10 | MGNX | -0.054% | -27.1% | 1741 |
| SCST@2004-01-02 | SAIA | 0.054% | 26.9% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.054% | 26.7% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.052% | 26.1% | 694 |
| AEGR@2010-10-22 | AEGR | 0.052% | 26.0% | 816 |
| TSE@2014-06-12 | TSE | 0.051% | 25.3% | 1470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00419 | 281.1% | 1.1783% | 58.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00506 | 109.7% | -0.5548% | -27.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00188 | 171.6% | -0.3228% | -16.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00212 | 130.0% | -0.2761% | -13.8% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00498 | -48.6% | -0.2416% | -12.1% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00555 | -42.5% | 0.2360% | 11.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00118 | 193.5% | 0.2286% | 11.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00174 | 130.4% | -0.2272% | -11.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00130 | 172.2% | 0.2246% | 11.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00234 | 95.9% | -0.2243% | -11.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 208% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.46% against -0.37%).
- Against the market: long side 0.15% a year (Sharpe 0.07), short side -0.53% (Sharpe -0.25; positive = its names lagged the market); long share -39%. Raw: long 8.03%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -80% | 0.29% | 0.17 | 0.67 |
| mid | 180% | -0.67% | -0.51 | 0.33 |
| high | -0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPII@2004-01-02 | INFI | 0.053% | -14.4% | 784 |
| SNCR@2006-06-15 | SNCR | 0.050% | -13.5% | 1493 |
| ADTN@2004-01-02 | ADTN | 0.049% | -13.2% | 2176 |
| TGI@2004-01-02 | TGI | -0.048% | 13.0% | 1463 |
| CVI@2007-10-23 | CVI | 0.047% | -12.7% | 2157 |
| SGMO@2004-01-02 | SGMO | -0.046% | 12.5% | 1674 |
| MMYT@2010-08-12 | MMYT | -0.046% | 12.4% | 1257 |
| ITCI@2014-01-31 | ITCI | 0.041% | -11.0% | 1395 |
| TRHC@2016-09-29 | TRHC | -0.041% | 11.0% | 924 |
| VECO@2004-01-02 | VECO | -0.041% | 11.0% | 2164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00200 | 230.9% | -0.4607% | 12.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00240 | 172.2% | 0.4135% | -11.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00212 | 193.5% | 0.4098% | -11.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00102 | 281.1% | 0.2857% | -7.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00226 | 106.0% | -0.2396% | 6.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00176 | 130.0% | -0.2294% | 6.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00174 | 109.7% | -0.1910% | 5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00152 | 121.7% | -0.1847% | 5.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00199 | 92.6% | 0.1840% | -5.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00160 | 112.4% | 0.1803% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.05 | 1.36 |

## Trials

Trials in this window, every evaluation counted: **72,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
