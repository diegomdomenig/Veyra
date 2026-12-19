# r2_fq86_fscore__c9

Control (one check alone): revenue / A_lag above 4 quarters earlier.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.53 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 11% / 53% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.28 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.28 |
| residual Sharpe after momentum and reversal | 0.34 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.26 |
| rank IC x 100 | 0.23 | 0.23 |
| IC t-stat | 2.78 | 3.06 |
| P&L t-stat, gross, unsmoothed | 1.51 | 0.86 |
| Sharpe, gross, best-net half-life | 0.51 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.34** | 0.12 | 0.03 | 0.17 |
| unsmoothed (h0) | 0.52 | 0.34 | 0.14 | 0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.05 | 0.08 | -0.03 | 0.04 | 0.10 | 0.34 | -0.08 | 0.19 | 0.03 | -0.11 | -0.16 | -0.10 | -0.08 | 0.44 | 0.28 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.52 | 0.05% | 0.41% | 3.2% |
| 2 | 0.04 | 0.49 | 0.05% | 0.36% | 2.9% |
| 5 | 0.08 | 0.51 | 0.11% | 0.35% | 2.8% |
| 10 | 0.09 | 0.52 | 0.13% | 0.34% | 2.7% |
| 20 | 0.12 | 0.53 | 0.16% | 0.33% | 2.6% |
| 40 | 0.12 | 0.51 | 0.17% | 0.30% | 2.4% |
| 60 | 0.11 | 0.49 | 0.16% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.22 | 0.23 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.23 | 0.24 | 0.23 | 0.21 | 0.22 | 0.23 | 0.21 | 0.23 | 0.22 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 1.23 | 0.64 | 2.03 | 1.36 | 1.20 | 0.70 |
| 2013 | 0.07 | 0.61 | 0.02 | -0.06 | -0.76 | 1.01 | 0.49 |
| 2014 | 0.60 | 2.42 | 1.89 | 2.71 | 2.05 | 2.42 | 1.92 |
| 2015 | 0.49 | 1.33 | 0.92 | 1.30 | 0.83 | 1.43 | 1.05 |
| 2016 | 0.09 | -1.16 | -1.53 | -1.13 | -1.56 | -1.32 | -1.66 |
| 2017 | 0.08 | 1.41 | 0.98 | 1.29 | 0.78 | 1.48 | 1.07 |
| 2018 | 0.21 | -0.15 | -0.62 | -0.30 | -0.84 | -0.51 | -0.96 |
| 2019 | -0.07 | -1.28 | -1.85 | -1.40 | -2.06 | -1.29 | -1.84 |
| 2020 | -0.42 | -0.36 | -0.67 | -0.61 | -0.95 | -0.40 | -0.72 |
| 2021 | 0.44 | 1.81 | 1.49 | 2.05 | 1.66 | 1.68 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.72% against 0.74%).
- Against the market: long side 0.71% a year (Sharpe 0.45), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.58%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.10% | -0.13 | 0.30 |
| mid | 101% | 0.75% | 0.97 | 0.32 |
| high | 13% | 0.09% | 0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.084% | 11.4% | 2185 |
| SPWRA@2008-09-30 | SPWR | 0.058% | 7.9% | 2290 |
| TSLA@2010-06-29 | TSLA | 0.057% | 7.6% | 2198 |
| NFLX@2004-01-02 | NFLX | -0.050% | -6.8% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.046% | 6.2% | 442 |
| RRGB@2004-01-02 | RRGB | 0.045% | 6.0% | 2226 |
| RUBI@2014-04-02 | MGNI | 0.042% | 5.6% | 795 |
| NTLA@2016-05-06 | NTLA | 0.039% | 5.2% | 717 |
| LE@2014-04-07 | LE | 0.036% | 4.8% | 1565 |
| AKN@2004-11-24 | AKRX | 0.033% | 4.5% | 1446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00140 | 134.8% | 0.1886% | 2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00258 | 68.6% | -0.1767% | -2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00133 | 112.4% | -0.1497% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1494% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00141 | 92.7% | 0.1308% | 1.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00146 | 88.3% | 0.1285% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1284% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00136 | -92.8% | 0.1257% | 1.7% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00096 | 130.0% | 0.1244% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00108 | 103.9% | 0.1118% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 76% of the gross P&L (10% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.70% against 0.71%).
- Against the market: long side 0.53% a year (Sharpe 0.32), short side 0.17% (Sharpe 0.14; positive = its names lagged the market); long share 76%. Raw: long 8.40%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.13% | -0.18 | 0.29 |
| mid | 88% | 0.62% | 0.79 | 0.32 |
| high | 31% | 0.22% | 0.31 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.080% | 11.2% | 2145 |
| SPWRA@2008-09-30 | SPWR | 0.056% | 7.9% | 2254 |
| NFLX@2004-01-02 | NFLX | -0.054% | -7.5% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.052% | 7.3% | 2158 |
| RUBI@2014-04-02 | MGNI | 0.043% | 6.1% | 795 |
| FLGT@2016-09-29 | FLGT | 0.043% | 6.0% | 442 |
| LE@2014-04-07 | LE | 0.041% | 5.7% | 1525 |
| CONN@2004-01-02 | CONN | -0.038% | -5.3% | 1696 |
| NTLA@2016-05-06 | NTLA | 0.037% | 5.2% | 717 |
| RRGB@2004-01-02 | RRGB | 0.037% | 5.1% | 2226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1990% | 2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00130 | 134.8% | 0.1759% | 2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1535% | -2.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00199 | 68.6% | -0.1364% | -1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00132 | 92.7% | 0.1221% | 1.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00207 | 55.4% | 0.1147% | 1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00122 | -92.8% | 0.1135% | 1.6% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00065 | 170.8% | 0.1119% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1086% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00071 | 151.2% | -0.1081% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.51 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **83,449**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
