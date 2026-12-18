# r2_ea5_surp_rev_margin_split__msz_prev_h42vs

EA5 margin persistence in percent (see __msz_prev_h63vs), held 42 sessions from this release, inverse-volatility sizing (plateau of the hold).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.50 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.37 | 0.44 |
| residual Sharpe after momentum and reversal | 0.71 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.49 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 2.86 | 3.14 |
| P&L t-stat, gross, unsmoothed | 1.10 | 1.31 |
| Sharpe, gross, best-net half-life | 0.73 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.71** | 0.11 | -0.02 | 0.26 |
| unsmoothed (h0) | 0.37 | 0.28 | 0.08 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | 0.04 | 0.03 | 0.01 | -0.03 | 0.45 | 0.07 | 0.23 | 0.10 | -0.29 | -0.24 | -0.16 | -0.19 | 0.16 | 0.26 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.37 | -1.42% | 1.62% | 12.9% |
| 2 | -0.86 | 0.40 | -0.84% | 1.03% | 8.2% |
| 5 | -0.50 | 0.50 | -0.45% | 0.70% | 5.6% |
| 10 | -0.24 | 0.56 | -0.22% | 0.51% | 4.0% |
| 20 | -0.02 | 0.65 | -0.02% | 0.41% | 3.2% |
| 40 | 0.13 | 0.71 | 0.12% | 0.35% | 2.8% |
| 60 | 0.19 | 0.73 | 0.18% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.15 | 0.13 | 0.16 | 0.19 | 0.21 | 0.21 | 0.20 | 0.22 | 0.19 | 0.19 | 0.18 | 0.20 | 0.19 | 0.18 | 0.17 | 0.18 | 0.17 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.19 | 1.21 | 0.86 | 1.73 | 1.09 | 1.21 | 0.86 |
| 2014 | -0.02 | -0.28 | -1.01 | -0.85 | -2.82 | -0.28 | -1.01 |
| 2015 | 0.07 | 1.06 | 0.46 | -0.11 | -2.11 | 1.06 | 0.46 |
| 2016 | -0.06 | -0.28 | -0.91 | -1.21 | -3.24 | -0.28 | -0.91 |
| 2017 | 0.18 | 1.80 | 1.06 | 0.91 | -1.61 | 1.80 | 1.06 |
| 2018 | 0.26 | 1.64 | 1.01 | 0.46 | -1.40 | 1.64 | 1.01 |
| 2019 | 0.09 | 0.03 | -0.56 | 0.26 | -1.78 | 0.03 | -0.56 |
| 2020 | 0.38 | 0.87 | 0.39 | 1.50 | 0.05 | 0.87 | 0.39 |
| 2021 | 0.27 | 0.96 | 0.40 | 0.49 | -1.23 | 0.96 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 0.68% against 0.72%).
- Against the market: long side 0.84% a year (Sharpe 0.45), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 117%. Raw: long 6.64%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.18% | 0.33 | 0.22 |
| mid | 46% | 0.33% | 0.49 | 0.27 |
| high | 28% | 0.20% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.115% | 16.0% | 1200 |
| SJM@2004-01-02 | SJM | 0.042% | 5.9% | 2082 |
| FO@2004-01-02 |  | 0.041% | 5.7% | 171 |
| CONN@2004-01-02 | CONN | 0.040% | 5.6% | 1639 |
| GIS@2004-01-02 | GIS | -0.034% | -4.7% | 2082 |
| TSS@2004-01-02 |  | -0.032% | -4.5% | 1494 |
| CRL@2004-01-02 | CRL | 0.031% | 4.4% | 2057 |
| STMP@2004-01-02 |  | 0.030% | 4.1% | 2018 |
| MPWR@2004-11-19 | MPWR | -0.028% | -3.9% | 1989 |
| GPN@2004-01-02 | GPN | -0.028% | -3.8% | 2077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-10 | SJM@2004-01-02 | SJM | 0.14267 | 2.0% | 0.2911% | 4.1% |  |
| 2013-10-10 | ADBE@2004-01-02 | ADBE | 0.06820 | 3.5% | 0.2365% | 3.3% |  |
| 2013-10-10 | GIS@2004-01-02 | GIS | -0.13927 | 1.6% | -0.2249% | -3.1% |  |
| 2013-10-15 | ESL@2004-01-02 | ESL | -0.06883 | -3.0% | 0.2053% | 2.9% |  |
| 2013-10-16 | GIS@2004-01-02 | GIS | -0.11196 | 1.8% | -0.2010% | -2.8% |  |
| 2013-10-16 | SJM@2004-01-02 | SJM | 0.13187 | 1.4% | 0.1904% | 2.7% |  |
| 2013-10-04 | VRNT@2004-01-02 | VRNT | -0.07695 | 2.4% | -0.1825% | -2.5% |  |
| 2013-10-15 | VRNT@2004-01-02 | VRNT | -0.05995 | -3.0% | 0.1797% | 2.5% |  |
| 2013-09-27 | GIS@2004-01-02 | GIS | -0.19739 | -0.9% | 0.1790% | 2.5% |  |
| 2013-10-08 | VRNT@2004-01-02 | VRNT | -0.07281 | -2.4% | 0.1778% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 31% of the gross P&L (13% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.38% against 0.41%).
- Against the market: long side 0.42% a year (Sharpe 0.21), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 6.23%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.03% | 0.04 | 0.22 |
| mid | 38% | 0.16% | 0.19 | 0.26 |
| high | 55% | 0.23% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.111% | 27.1% | 768 |
| EV@2004-01-02 |  | 0.072% | 17.7% | 1160 |
| CMTL@2004-01-02 | CMTL | 0.065% | 15.9% | 686 |
| AVAV@2007-01-23 | AVAV | -0.054% | -13.1% | 586 |
| PETS@2004-01-23 | PETS | -0.052% | -12.8% | 1092 |
| BBBY@2004-01-02 | BBBY | 0.042% | 10.3% | 1154 |
| HPQ@2004-01-02 | HPQ | -0.041% | -10.0% | 1369 |
| JBL@2004-01-02 | JBL | -0.040% | -9.9% | 1270 |
| CONN@2004-01-02 | CONN | 0.040% | 9.8% | 783 |
| ADBE@2004-01-02 | ADBE | 0.039% | 9.5% | 1391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | EV@2004-01-02 | EV | 0.01118 | 48.1% | 0.5384% | 13.2% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.01326 | 30.3% | -0.4014% | -9.8% |  |
| 2014-01-16 | BBY@2004-01-02 | BBY | 0.01044 | -28.6% | -0.2984% | -7.3% |  |
| 2013-10-10 | SJM@2004-01-02 | SJM | 0.13457 | 2.0% | 0.2746% | 6.7% |  |
| 2013-10-04 | STZ@2004-01-02 | STZ | -0.09008 | 3.0% | -0.2726% | -6.7% |  |
| 2021-01-27 | PETS@2004-01-23 | PETS | -0.00765 | 33.6% | -0.2575% | -6.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00292 | 82.0% | 0.2394% | 5.8% |  |
| 2014-01-14 | GME@2004-01-02 | GME | 0.01155 | -19.9% | -0.2297% | -5.6% |  |
| 2013-10-10 | ADBE@2004-01-02 | ADBE | 0.06143 | 3.5% | 0.2130% | 5.2% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00516 | 40.2% | 0.2074% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **41,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
