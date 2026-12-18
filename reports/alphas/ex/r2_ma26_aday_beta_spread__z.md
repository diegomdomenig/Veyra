# r2_ma26_aday_beta_spread__z

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the main with a winsorised z-score in place of the rank (the size of the spread sizes the bet).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.70 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.65 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 13% / -27% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.45 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.32 | 0.16 |
| residual Sharpe after momentum and reversal | 0.70 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.49 |
| rank IC x 100 | 0.28 | 0.13 |
| IC t-stat | 1.36 | 0.47 |
| P&L t-stat, gross, unsmoothed | 1.06 | 0.51 |
| Sharpe, gross, best-net half-life | 0.62 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.21 |
| best-net half-life | 20 | 10 |
| style R² | 0.12 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.62 | **0.70** | 0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.36 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.11 | -0.04 | 0.09 | -0.23 | 0.02 | 0.11 | 0.03 | 0.03 | -0.03 | -0.04 | -0.09 | -0.05 | -0.14 | 0.12 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.23 | 0.32 | -2.82% | 2.98% | 23.6% |
| 2 | -1.30 | 0.50 | -1.69% | 2.18% | 17.3% |
| 5 | -0.35 | 0.43 | -0.55% | 1.01% | 8.0% |
| 10 | 0.28 | 0.62 | 0.43% | 0.27% | 2.1% |
| 20 | 0.29 | 0.62 | 0.43% | 0.25% | 2.0% |
| 40 | 0.27 | 0.60 | 0.39% | 0.25% | 2.0% |
| 60 | 0.27 | 0.61 | 0.39% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.53 | 0.11 | 0.19 | 0.22 | 0.48 | 0.02 | 0.30 | 0.13 | 0.06 | 0.02 | 0.33 | 0.82 | 0.36 | 0.27 | 0.16 | 0.42 | 0.21 | -0.27 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.10 | 0.73 | 0.39 | -5.64 | 1.10 | 0.73 |
| 2013 | 0.19 | -0.53 | -1.04 | -0.48 | -6.74 | -0.53 | -1.04 |
| 2014 | -0.15 | 1.28 | 0.81 | -0.31 | -5.54 | 1.28 | 0.81 |
| 2015 | -0.56 | 1.33 | 0.91 | -0.74 | -5.70 | 1.33 | 0.91 |
| 2016 | -0.46 | -0.99 | -1.36 | -0.58 | -4.11 | -0.99 | -1.36 |
| 2017 | 0.32 | -0.51 | -0.91 | 0.07 | -5.08 | -0.51 | -0.91 |
| 2018 | 1.45 | 2.78 | 2.45 | 2.61 | -4.16 | 2.78 | 2.45 |
| 2019 | 0.62 | -0.15 | -0.53 | 0.95 | -5.63 | -0.15 | -0.53 |
| 2020 | 1.00 | 1.36 | 1.10 | 1.25 | -1.42 | 1.36 | 1.10 |
| 2021 | 0.06 | 0.07 | -0.19 | -0.22 | -4.16 | 0.07 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.62

- Top 1% of name-days: -66% of the gross P&L (13% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.96% against 0.93%).
- Against the market: long side 0.80% a year (Sharpe 0.75), short side 0.14% (Sharpe 0.16; positive = its names lagged the market); long share 85%. Raw: long 8.67%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.80% | 0.81 | 0.34 |
| mid | -2% | -0.02% | -0.02 | 0.33 |
| high | 16% | 0.15% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.055% | -5.9% | 429 |
| NVAX@2004-01-02 | NVAX | -0.045% | -4.8% | 974 |
| TSLA@2010-06-29 | TSLA | -0.044% | -4.7% | 2425 |
| FLGT@2016-09-29 | FLGT | 0.043% | 4.6% | 441 |
| ALGN@2004-01-02 | ALGN | -0.042% | -4.6% | 2517 |
| GME@2004-01-02 | GME | -0.042% | -4.5% | 2281 |
| LYV@2005-12-22 | LYV | 0.039% | 4.2% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.037% | -4.0% | 2517 |
| PTC@2004-01-02 | PAR | -0.036% | -3.9% | 441 |
| CD@2004-01-02 | CAR | -0.031% | -3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00155 | 112.2% | 0.1739% | 1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00107 | 114.4% | -0.1227% | -1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00174 | 68.6% | 0.1195% | 1.3% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00280 | 41.0% | -0.1147% | -1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00104 | 108.3% | -0.1130% | -1.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00156 | 65.8% | 0.1029% | 1.1% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00279 | 35.9% | -0.1002% | -1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00112 | 87.3% | -0.0976% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00074 | 130.0% | 0.0962% | 1.0% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | 0.00206 | -46.3% | -0.0953% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.20% against 0.19%).
- Against the market: long side 0.06% a year (Sharpe 0.12), short side 0.13% (Sharpe 0.41; positive = its names lagged the market); long share 30%. Raw: long 2.14%, short -1.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.20% | 0.57 | 0.04 |
| mid | 30% | 0.06% | 0.18 | 0.04 |
| high | -34% | -0.07% | -0.25 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.014% | -7.2% | 284 |
| EGY@2004-07-21 | EGY | 0.013% | 6.7% | 95 |
| TRGP@2010-12-07 | TRGP | -0.011% | -5.8% | 284 |
| MSG@2010-02-10 |  | -0.010% | -5.5% | 297 |
| SNCR@2006-06-15 | SNCR | -0.010% | -5.4% | 199 |
| RCII@2004-01-02 | RCII | -0.010% | -5.3% | 310 |
| TSLA@2010-06-29 | TSLA | -0.010% | -5.2% | 298 |
| OXY@2004-01-02 | OXY | 0.009% | 5.0% | 310 |
| LRN@2007-12-13 | LRN | 0.009% | 4.9% | 310 |
| ALGN@2004-01-02 | ALGN | -0.009% | -4.6% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00157 | -42.8% | 0.0673% | 3.5% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.00126 | -43.6% | -0.0551% | -2.9% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00149 | 35.9% | -0.0535% | -2.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00102 | 51.7% | 0.0527% | 2.8% |  |
| 2015-08-07 | LXU@2004-01-02 | LXU | -0.00152 | -34.4% | 0.0522% | 2.7% |  |
| 2014-02-20 | UNTD@2004-01-02 | UNTD | -0.00168 | 29.5% | -0.0496% | -2.6% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | -0.00090 | 54.8% | -0.0491% | -2.6% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00079 | 61.9% | -0.0490% | -2.6% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | -0.00105 | -46.1% | 0.0484% | 2.5% |  |
| 2020-04-29 | NCLH@2013-01-18 | NCLH | 0.00186 | 25.4% | 0.0473% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.33 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **63,324**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
