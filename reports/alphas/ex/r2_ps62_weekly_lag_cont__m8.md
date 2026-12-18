# r2_ps62_weekly_lag_cont__m8

Mean of z at lags 5, 10, ..., 40 (eight weekly lags).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -215% / 14% / 46% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.18% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.15 |
| residual Sharpe after momentum and reversal | -0.08 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.09 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 1.17 | 0.91 |
| P&L t-stat, gross, unsmoothed | -0.46 | -0.50 |
| Sharpe, gross, best-net half-life | 0.22 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **-0.08** | 0.92 | -0.14 | 0.84 |
| unsmoothed (h0) | -0.16 | 0.03 | 0.18 | -0.25 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.22 | 0.10 | 0.05 | -0.04 | -0.10 | 0.84 | 0.09 | 0.32 | 0.28 | -0.34 | -0.37 | -0.30 | -0.28 | 0.23 | 0.82 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.62 | -0.16 | -17.72% | 17.11% | 135.8% |
| 2 | -2.93 | -0.25 | -9.59% | 8.53% | 67.7% |
| 5 | -1.54 | -0.25 | -5.40% | 4.27% | 33.9% |
| 10 | -0.92 | -0.16 | -3.39% | 2.56% | 20.3% |
| 20 | -0.49 | -0.01 | -1.95% | 1.66% | 13.1% |
| 40 | -0.19 | 0.13 | -0.84% | 1.17% | 9.3% |
| 60 | -0.05 | 0.22 | -0.25% | 1.00% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.11 | 0.19 | -0.04 | 0.10 | 0.10 | 0.16 | 0.18 | 0.07 | 0.05 | 0.05 | 0.17 | 0.31 | 0.14 | 0.05 | 0.00 | 0.24 | 0.32 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -0.79 | -1.16 | 0.39 | -11.42 | -0.79 | -1.16 |
| 2013 | -0.07 | 0.58 | 0.16 | -0.25 | -14.90 | 0.58 | 0.16 |
| 2014 | -0.28 | 0.44 | 0.08 | 0.00 | -10.10 | 0.44 | 0.08 |
| 2015 | 0.64 | 1.32 | 1.09 | 1.28 | -6.25 | 1.32 | 1.09 |
| 2016 | 0.16 | -1.35 | -1.72 | 0.72 | -7.26 | -1.35 | -1.72 |
| 2017 | -0.41 | 0.46 | 0.11 | -1.18 | -11.34 | 0.46 | 0.11 |
| 2018 | 0.17 | 1.11 | 0.80 | -0.13 | -10.24 | 1.11 | 0.80 |
| 2019 | 0.14 | -0.61 | -0.91 | 0.30 | -9.27 | -0.61 | -0.91 |
| 2020 | 0.32 | 0.14 | -0.02 | -1.28 | -5.18 | 0.14 | -0.02 |
| 2021 | 0.22 | 0.69 | 0.41 | -0.35 | -6.40 | 0.69 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -215% of the gross P&L (14% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.92% against 1.00%).
- Against the market: long side 0.82% a year (Sharpe 0.34), short side 0.18% (Sharpe 0.08; positive = its names lagged the market); long share 82%. Raw: long 8.68%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.08% | -0.06 | 0.32 |
| mid | 77% | 0.77% | 0.41 | 0.34 |
| high | 31% | 0.31% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.070% | 7.0% | 2014 |
| INHX@2004-06-04 |  | 0.069% | 6.9% | 40 |
| TNDM@2013-11-14 | TNDM | 0.053% | 5.3% | 903 |
| GME@2004-01-02 | GME | 0.043% | 4.3% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.040% | 4.0% | 989 |
| NVDA@2004-01-02 | NVDA | 0.039% | 3.9% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.038% | 3.8% | 1407 |
| SQ@2015-11-19 | SQ | 0.038% | 3.8% | 1279 |
| NVAX@2004-01-02 | NVAX | 0.036% | 3.6% | 985 |
| AEGR@2010-10-22 | AEGR | 0.036% | 3.6% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00486 | 140.1% | 0.6805% | 6.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00200 | 281.1% | 0.5628% | 5.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00202 | 109.7% | -0.2213% | -2.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00269 | -81.2% | -0.2184% | -2.2% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2108% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1907% | -1.9% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00372 | -48.6% | -0.1808% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1655% | -1.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00250 | 65.4% | -0.1632% | -1.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00322 | 47.2% | 0.1517% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 139% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.48% against -0.37%).
- Against the market: long side -0.30% a year (Sharpe -0.26), short side -0.07% (Sharpe -0.05; positive = its names lagged the market); long share 82%. Raw: long 7.57%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.01% | -0.01 | 0.34 |
| mid | -5% | 0.02% | 0.02 | 0.34 |
| high | 103% | -0.38% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.040% | -10.8% | 2014 |
| GME@2004-01-02 | GME | 0.036% | -9.8% | 2285 |
| WATT@2014-03-28 | WATT | -0.027% | 7.3% | 669 |
| GES@2004-01-02 | GES | -0.026% | 7.1% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.025% | -7.0% | 1595 |
| CD@2004-01-02 | CAR | -0.025% | 6.8% | 2517 |
| WVE@2015-11-11 | WVE | -0.024% | 6.7% | 632 |
| SZI@2004-05-12 | XPO | -0.024% | 6.5% | 2370 |
| MMYT@2010-08-12 | MMYT | -0.024% | 6.5% | 1258 |
| SGMO@2004-01-02 | SGMO | -0.023% | 6.4% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00121 | 193.5% | 0.2350% | -6.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00073 | 281.1% | 0.2061% | -5.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00109 | 172.2% | 0.1869% | -5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1630% | -4.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1496% | -4.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00127 | 106.0% | -0.1350% | 3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1242% | -3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00107 | 114.4% | -0.1226% | 3.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00102 | 109.7% | -0.1121% | 3.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00104 | 95.9% | -0.0995% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.18 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **71,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
