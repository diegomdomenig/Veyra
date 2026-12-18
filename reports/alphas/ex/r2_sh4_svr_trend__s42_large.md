# r2_sh4_svr_trend__s42_large

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), traded in the more liquid half only (mirror).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.79 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.06 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 14% / -11% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.84% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.81 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.87 | 0.78 |
| residual Sharpe after momentum and reversal | 0.79 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.92 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.27 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.97 | 2.55 |
| Sharpe, gross, best-net half-life | 0.92 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.92 | **0.79** | 0.06 | 0.04 | 0.05 |
| unsmoothed (h0) | 0.87 | 0.75 | 0.04 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.03 | -0.07 | 0.04 | 0.06 | 0.16 | -0.15 | -0.03 | 0.10 | -0.05 | 0.01 | -0.04 | 0.02 | 0.06 | 0.10 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.87 | -0.19% | 1.12% | 8.9% |
| 2 | 0.15 | 0.88 | 0.20% | 0.73% | 5.8% |
| 5 | 0.23 | 0.87 | 0.31% | 0.61% | 4.8% |
| 10 | 0.25 | 0.84 | 0.34% | 0.53% | 4.2% |
| 20 | 0.32 | 0.84 | 0.43% | 0.46% | 3.6% |
| 40 | 0.43 | 0.89 | 0.61% | 0.40% | 3.2% |
| 60 | 0.50 | 0.92 | 0.72% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.13 | 0.14 | 0.14 | 0.15 | 0.16 | 0.15 | 0.14 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.11 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.78 | 1.27 | 1.84 | 0.51 | 1.78 | 1.27 |
| 2013 | 0.38 | 0.36 | -0.16 | 2.30 | 0.88 | 0.36 | -0.16 |
| 2014 | 0.33 | 0.41 | -0.10 | 1.42 | -0.03 | 0.41 | -0.10 |
| 2015 | -0.03 | -0.27 | -0.77 | 0.08 | -1.02 | -0.27 | -0.77 |
| 2016 | 0.03 | 1.11 | 0.67 | 0.47 | -0.53 | 1.11 | 0.67 |
| 2017 | -0.03 | 2.66 | 2.15 | 1.82 | 0.54 | 2.66 | 2.15 |
| 2018 | 0.19 | 0.87 | 0.34 | 0.56 | -0.56 | 0.87 | 0.34 |
| 2019 | -0.09 | 0.88 | 0.40 | 0.10 | -0.86 | 0.88 | 0.40 |
| 2020 | 0.08 | -0.55 | -0.86 | 0.26 | -0.36 | -0.55 | -0.86 |
| 2021 | 0.01 | 2.88 | 2.53 | 1.21 | 0.39 | 2.88 | 2.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.92

- Top 1% of name-days: 29% of the gross P&L (14% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.50% against 1.35%).
- Against the market: long side 0.54% a year (Sharpe 0.30), short side 0.84% (Sharpe 0.48; positive = its names lagged the market); long share 39%. Raw: long 8.38%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.05 | 0.01 |
| mid | 40% | 0.55% | 0.52 | 0.36 |
| high | 60% | 0.81% | 0.70 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.095% | -7.1% | 2284 |
| CLR@2007-05-15 | CLR | -0.060% | -4.4% | 2517 |
| IMMU@2004-01-02 |  | 0.053% | 3.9% | 775 |
| SQ@2015-11-19 | SQ | -0.050% | -3.7% | 1278 |
| FSLR@2006-11-17 | FSLR | 0.044% | 3.3% | 2517 |
| FCEL@2004-01-02 | FCEL | -0.040% | -3.0% | 272 |
| DFNS@2020-03-23 | IRNT | 0.040% | 2.9% | 41 |
| ARRY@2004-01-02 |  | 0.039% | 2.9% | 689 |
| SOLR@2008-07-24 |  | -0.039% | -2.9% | 474 |
| SVU@2004-01-02 |  | -0.038% | -2.8% | 991 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3527% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00159 | 140.1% | -0.2222% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00239 | -92.8% | -0.2218% | -1.6% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00225 | 98.0% | 0.2200% | 1.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00366 | 59.9% | -0.2191% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00159 | 134.8% | -0.2138% | -1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00188 | 95.2% | 0.1790% | 1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00208 | 85.8% | -0.1788% | -1.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00203 | -84.5% | 0.1719% | 1.3% | yes |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00261 | 61.9% | -0.1614% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.30% against 1.17%).
- Against the market: long side 0.74% a year (Sharpe 0.42), short side 0.44% (Sharpe 0.25; positive = its names lagged the market); long share 63%. Raw: long 8.59%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.04 | 0.00 |
| mid | 22% | 0.25% | 0.26 | 0.34 |
| high | 78% | 0.92% | 0.81 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.089% | -7.6% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.046% | -3.9% | 1360 |
| WFR@2004-01-02 | SUNE | -0.043% | -3.7% | 669 |
| IPOA@2017-09-29 | SPCE | -0.041% | -3.5% | 518 |
| EAT@2004-01-02 | EAT | -0.039% | -3.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.039% | -3.3% | 2232 |
| APA@2004-01-02 | APA | -0.039% | -3.3% | 2495 |
| CIEN@2004-01-02 | CIEN | 0.036% | 3.1% | 2517 |
| CCw@2015-06-19 | CC | 0.036% | 3.0% | 1034 |
| SM@2004-01-02 | SM | 0.035% | 3.0% | 2287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00248 | 74.6% | -0.1850% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00165 | -92.8% | -0.1532% | -1.3% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00108 | 140.1% | -0.1515% | -1.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00207 | -69.6% | -0.1442% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00048 | 295.4% | -0.1417% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1385% | -1.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00194 | 70.0% | 0.1358% | 1.2% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00253 | -52.4% | 0.1323% | 1.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00153 | 85.8% | -0.1309% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00122 | 97.6% | -0.1192% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | 0.06 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **61,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
