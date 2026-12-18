# r2_ma26_aday_beta_spread__w1000

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 1,000-session window (the catalogue's 1,260 capped by the 4-year rule).

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.75 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.73 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.51 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.50 | 0.26 |
| residual Sharpe after momentum and reversal | 0.75 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.53 |
| rank IC x 100 | 0.51 | 0.36 |
| IC t-stat | 2.25 | 1.26 |
| P&L t-stat, gross, unsmoothed | 1.64 | 0.83 |
| Sharpe, gross, best-net half-life | 0.72 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.26 |
| best-net half-life | 40 | 10 |
| style R² | 0.18 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.72 | **0.75** | 0.06 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.50 | 0.52 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.06 | -0.08 | 0.11 | -0.27 | 0.15 | 0.09 | 0.15 | 0.05 | -0.16 | -0.18 | -0.17 | -0.15 | -0.03 | 0.18 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.24 | 0.50 | -2.73% | 2.98% | 23.6% |
| 2 | -1.33 | 0.49 | -1.70% | 2.19% | 17.3% |
| 5 | -0.21 | 0.59 | -0.33% | 1.02% | 8.1% |
| 10 | 0.35 | 0.69 | 0.53% | 0.26% | 2.1% |
| 20 | 0.37 | 0.71 | 0.56% | 0.25% | 2.0% |
| 40 | 0.38 | 0.72 | 0.57% | 0.24% | 1.9% |
| 60 | 0.38 | 0.72 | 0.56% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.54 | 0.12 | 0.42 | 0.07 | 0.47 | 0.22 | 0.47 | 0.36 | 0.29 | 0.08 | 0.41 | 0.63 | 0.54 | 0.40 | 0.31 | 0.48 | 0.17 | -0.03 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.67 | 1.32 | -0.58 | -5.57 | 1.67 | 1.32 |
| 2013 | 0.62 | 0.70 | 0.29 | 0.23 | -5.62 | 0.70 | 0.29 |
| 2014 | -0.05 | 1.43 | 1.05 | -0.39 | -6.37 | 1.43 | 1.05 |
| 2015 | -0.42 | 1.13 | 0.75 | -1.94 | -7.26 | 1.13 | 0.75 |
| 2016 | -0.24 | -1.46 | -1.87 | -0.24 | -4.07 | -1.46 | -1.87 |
| 2017 | 0.47 | -0.80 | -1.25 | 0.41 | -5.12 | -0.80 | -1.25 |
| 2018 | 2.12 | 3.09 | 2.76 | 3.12 | -2.84 | 3.09 | 2.76 |
| 2019 | 1.14 | -0.45 | -0.77 | 1.85 | -5.02 | -0.45 | -0.77 |
| 2020 | 0.99 | 1.54 | 1.25 | 1.06 | -1.88 | 1.54 | 1.25 |
| 2021 | 0.35 | -0.18 | -0.45 | 0.24 | -3.68 | -0.18 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.72

- Top 1% of name-days: -42% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.06% against 1.06%).
- Against the market: long side 0.88% a year (Sharpe 0.95), short side 0.19% (Sharpe 0.21; positive = its names lagged the market); long share 82%. Raw: long 8.74%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.91% | 0.76 | 0.34 |
| mid | 5% | 0.05% | 0.04 | 0.33 |
| high | 9% | 0.10% | 0.14 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.052% | -4.9% | 440 |
| FLGT@2016-09-29 | FLGT | 0.045% | 4.3% | 441 |
| MPWR@2004-11-19 | MPWR | -0.042% | -4.0% | 2517 |
| POOL@2004-01-02 | POOL | 0.041% | 3.9% | 2517 |
| APPF@2015-06-26 | APPF | -0.037% | -3.5% | 1047 |
| ALGN@2004-01-02 | ALGN | -0.037% | -3.5% | 2517 |
| TDG@2006-03-15 | TDG | 0.036% | 3.4% | 2517 |
| GLOB@2014-07-18 | GLOB | 0.035% | 3.3% | 1300 |
| SGMS@2004-01-02 | SGMS | 0.035% | 3.3% | 2517 |
| SNPS@2004-01-02 | SNPS | -0.035% | -3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00217 | 68.6% | 0.1490% | 1.4% |  |
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00313 | 41.0% | -0.1282% | -1.2% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00348 | 35.9% | -0.1247% | -1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00146 | 84.2% | 0.1233% | 1.2% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00185 | 65.8% | 0.1220% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1171% | -1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00133 | 87.3% | -0.1160% | -1.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00141 | 82.2% | 0.1155% | 1.1% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.00322 | 35.4% | -0.1142% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00087 | 130.0% | 0.1132% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -15% of the gross P&L (11% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.29% against 0.28%).
- Against the market: long side 0.12% a year (Sharpe 0.30), short side 0.16% (Sharpe 0.49; positive = its names lagged the market); long share 43%. Raw: long 2.20%, short -1.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.21% | 0.60 | 0.04 |
| mid | 37% | 0.10% | 0.32 | 0.04 |
| high | -10% | -0.03% | -0.11 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LRN@2007-12-13 | LRN | 0.011% | 4.0% | 310 |
| SNCR@2006-06-15 | SNCR | -0.011% | -3.9% | 199 |
| IRBT@2005-11-09 | IRBT | -0.011% | -3.9% | 310 |
| GME@2004-01-02 | GME | -0.010% | -3.7% | 284 |
| EGY@2004-07-21 | EGY | 0.010% | 3.6% | 95 |
| SFL@2004-06-17 | SFL | -0.010% | -3.4% | 310 |
| MSG@2010-02-10 |  | -0.010% | -3.4% | 284 |
| ERTS@2004-01-02 | EA | -0.009% | -3.3% | 310 |
| CHRS@2014-11-06 | CHRS | -0.009% | -3.3% | 149 |
| GHDX@2005-09-29 |  | 0.009% | 3.3% | 246 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00096 | 61.9% | -0.0596% | -2.1% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | -0.00107 | 54.8% | -0.0584% | -2.1% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00155 | 35.9% | -0.0557% | -2.0% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.00103 | -53.5% | 0.0550% | 1.9% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00102 | 51.7% | 0.0529% | 1.9% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00119 | 43.3% | -0.0514% | -1.8% |  |
| 2018-11-02 | CPS@2013-10-17 | CPS | 0.00184 | -24.1% | -0.0444% | -1.6% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | -0.00159 | -27.7% | 0.0440% | 1.6% |  |
| 2018-04-06 | NLNK@2011-11-11 | NLNK | -0.00103 | -42.6% | 0.0440% | 1.6% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00074 | 59.0% | -0.0439% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.53 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **63,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
