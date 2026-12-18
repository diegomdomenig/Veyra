# r2_ma26_aday_beta_spread__w1000_h2

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 1,000-session window, held over the A-day and the session after it.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.77 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 13% / -7% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.99 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.57 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.57 | 0.48 |
| residual Sharpe after momentum and reversal | 0.77 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.56 |
| rank IC x 100 | 0.53 | 0.54 |
| IC t-stat | 3.08 | 2.42 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.47 |
| Sharpe, gross, best-net half-life | 0.73 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.28 |
| best-net half-life | 60 | 10 |
| style R² | 0.17 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.77** | 0.06 | -0.04 | 0.04 |
| unsmoothed (h0) | 0.57 | 0.58 | -0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.06 | -0.08 | 0.11 | -0.27 | 0.14 | 0.09 | 0.13 | 0.05 | -0.14 | -0.16 | -0.16 | -0.14 | -0.04 | 0.17 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | 0.57 | -2.33% | 2.78% | 22.0% |
| 2 | -1.04 | 0.66 | -1.39% | 2.11% | 16.7% |
| 5 | -0.12 | 0.56 | -0.18% | 0.81% | 6.4% |
| 10 | 0.35 | 0.69 | 0.55% | 0.27% | 2.1% |
| 20 | 0.38 | 0.71 | 0.57% | 0.25% | 2.0% |
| 40 | 0.40 | 0.73 | 0.59% | 0.24% | 1.9% |
| 60 | 0.40 | 0.73 | 0.60% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.33 | 0.25 | 0.24 | 0.29 | 0.34 | 0.30 | 0.41 | 0.32 | 0.16 | 0.28 | 0.51 | 0.54 | 0.49 | 0.40 | 0.41 | 0.34 | 0.12 | 0.21 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 1.65 | 1.31 | 0.41 | -3.16 | 1.65 | 1.31 |
| 2013 | 0.77 | 0.61 | 0.20 | 0.56 | -4.02 | 0.61 | 0.20 |
| 2014 | 0.28 | 1.35 | 0.95 | -0.05 | -5.27 | 1.35 | 0.95 |
| 2015 | 0.10 | 1.11 | 0.71 | -0.66 | -5.74 | 1.11 | 0.71 |
| 2016 | -0.29 | -1.48 | -1.89 | -0.17 | -2.96 | -1.48 | -1.89 |
| 2017 | 0.52 | -0.75 | -1.18 | 0.48 | -3.32 | -0.75 | -1.18 |
| 2018 | 1.89 | 3.14 | 2.82 | 3.60 | -0.41 | 3.14 | 2.82 |
| 2019 | 0.31 | -0.35 | -0.66 | -0.26 | -3.81 | -0.35 | -0.66 |
| 2020 | 0.76 | 1.56 | 1.28 | 1.07 | -0.54 | 1.56 | 1.28 |
| 2021 | 0.44 | -0.06 | -0.33 | 0.40 | -2.23 | -0.06 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -39% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.09% against 1.09%).
- Against the market: long side 0.89% a year (Sharpe 0.95), short side 0.20% (Sharpe 0.22; positive = its names lagged the market); long share 82%. Raw: long 8.76%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.88% | 0.75 | 0.34 |
| mid | 6% | 0.07% | 0.06 | 0.33 |
| high | 12% | 0.13% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.049% | -4.5% | 440 |
| FLGT@2016-09-29 | FLGT | 0.043% | 4.0% | 441 |
| MPWR@2004-11-19 | MPWR | -0.042% | -3.8% | 2517 |
| POOL@2004-01-02 | POOL | 0.038% | 3.5% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.037% | -3.4% | 2517 |
| APPF@2015-06-26 | APPF | -0.036% | -3.3% | 1047 |
| TDG@2006-03-15 | TDG | 0.035% | 3.2% | 2517 |
| GLOB@2014-07-18 | GLOB | 0.034% | 3.1% | 1300 |
| ROP@2004-01-02 | ROP | -0.034% | -3.1% | 2517 |
| SNPS@2004-01-02 | SNPS | -0.033% | -3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00201 | 68.6% | 0.1378% | 1.3% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00309 | 41.0% | -0.1265% | -1.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00187 | 65.8% | 0.1228% | 1.1% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00334 | 35.9% | -0.1200% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00140 | 84.2% | 0.1179% | 1.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00139 | 82.2% | 0.1140% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00101 | 112.2% | 0.1138% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1132% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00098 | 114.4% | -0.1120% | -1.0% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.00305 | 35.4% | -0.1082% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -19% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.54% against 0.51%).
- Against the market: long side 0.34% a year (Sharpe 0.56), short side 0.16% (Sharpe 0.33; positive = its names lagged the market); long share 68%. Raw: long 2.03%, short -1.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.21% | 0.41 | 0.08 |
| mid | 49% | 0.25% | 0.46 | 0.08 |
| high | 10% | 0.05% | 0.14 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LRN@2007-12-13 | LRN | 0.017% | 3.3% | 607 |
| MFRM@2011-11-18 |  | -0.017% | -3.3% | 154 |
| STRP@2013-08-01 | STRP | -0.016% | -3.2% | 133 |
| CPHD@2004-01-02 |  | 0.016% | 3.1% | 296 |
| SFL@2004-06-17 | SFL | -0.015% | -3.0% | 607 |
| AER@2006-11-21 | AER | 0.015% | 2.9% | 607 |
| WIX@2013-11-06 | WIX | 0.014% | 2.8% | 327 |
| IMMU@2004-01-02 | IMMU | 0.014% | 2.7% | 221 |
| POOL@2004-01-02 | POOL | 0.013% | 2.6% | 607 |
| ALGN@2004-01-02 | ALGN | -0.013% | -2.6% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00150 | 114.4% | -0.1711% | -3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00070 | 151.2% | -0.1055% | -2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0930% | 1.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00145 | 55.4% | 0.0802% | 1.6% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00148 | -52.5% | -0.0779% | -1.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00092 | -75.9% | 0.0700% | 1.4% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | 0.00114 | -53.7% | -0.0613% | -1.2% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.00134 | 45.4% | -0.0606% | -1.2% |  |
| 2016-02-08 | WMB@2004-01-02 | WMB | -0.00172 | -34.8% | 0.0600% | 1.2% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00096 | 61.9% | -0.0596% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.45 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **64,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
