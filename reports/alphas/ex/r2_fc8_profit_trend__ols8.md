# r2_fc8_profit_trend__ols8

Gross-profit / assets[1] slope over 8 quarters without quarter-of-year intercepts (a plain time trend: weights the latest and oldest quarters most).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.64 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 13% / 35% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / -0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.42 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.51 | 0.27 |
| residual Sharpe after momentum and reversal | 0.64 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.44 |
| rank IC x 100 | 0.32 | 0.36 |
| IC t-stat | 3.42 | 3.48 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.80 |
| Sharpe, gross, best-net half-life | 0.70 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.15 |
| best-net half-life | 60 | 20 |
| style R² | 0.10 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.70 | **0.64** | 0.11 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.51 | 0.43 | 0.14 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.01 | 0.01 | 0.02 | -0.03 | 0.24 | -0.01 | 0.11 | 0.02 | -0.01 | -0.06 | -0.01 | -0.04 | 0.20 | 0.10 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.51 | 0.20% | 0.44% | 3.5% |
| 2 | 0.16 | 0.52 | 0.28% | 0.37% | 2.9% |
| 5 | 0.24 | 0.58 | 0.41% | 0.34% | 2.7% |
| 10 | 0.31 | 0.64 | 0.53% | 0.33% | 2.6% |
| 20 | 0.38 | 0.70 | 0.65% | 0.31% | 2.5% |
| 40 | 0.38 | 0.70 | 0.67% | 0.30% | 2.4% |
| 60 | 0.39 | 0.70 | 0.68% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.30 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 | 0.30 | 0.31 | 0.30 | 0.31 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.32 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.97 | 1.70 | 1.36 | 1.82 | 1.37 | 1.44 | 1.10 |
| 2013 | 0.52 | 1.27 | 0.86 | 1.34 | 0.82 | 1.13 | 0.74 |
| 2014 | 0.64 | 2.87 | 2.48 | 2.15 | 1.65 | 3.25 | 2.88 |
| 2015 | 0.60 | 1.01 | 0.63 | 0.51 | 0.04 | 1.46 | 1.10 |
| 2016 | 0.09 | -0.47 | -0.77 | -0.70 | -1.08 | -0.37 | -0.66 |
| 2017 | 0.59 | 0.50 | 0.20 | 0.52 | 0.14 | 0.30 | 0.01 |
| 2018 | -0.02 | 0.11 | -0.22 | -0.03 | -0.44 | 0.25 | -0.05 |
| 2019 | -0.26 | 0.19 | -0.19 | -0.16 | -0.62 | 0.33 | -0.04 |
| 2020 | -0.77 | -1.95 | -2.26 | -2.35 | -2.68 | -1.57 | -1.86 |
| 2021 | 0.86 | 2.58 | 2.33 | 2.82 | 2.52 | 1.85 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.70

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.21% against 1.22%).
- Against the market: long side 1.72% a year (Sharpe 0.97), short side -0.51% (Sharpe -0.30; positive = its names lagged the market); long share 142%. Raw: long 9.60%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.04 | 0.31 |
| mid | 61% | 0.74% | 0.76 | 0.32 |
| high | 36% | 0.44% | 0.50 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.067% | 5.5% | 442 |
| NVCR@2015-10-02 | NVCR | 0.061% | 5.0% | 1051 |
| GPS@2004-01-02 | GPS | -0.057% | -4.6% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.056% | 4.6% | 442 |
| RUBI@2014-04-02 | MGNI | 0.054% | 4.4% | 795 |
| LE@2014-04-07 | LE | 0.050% | 4.1% | 1653 |
| HZNP@2011-07-28 | HZNP | 0.049% | 4.0% | 1993 |
| CHS@2004-01-02 | CHS | 0.047% | 3.9% | 1822 |
| SPWRA@2008-09-30 | SPWR | 0.047% | 3.9% | 2205 |
| EXAS@2004-01-02 | EXAS | 0.046% | 3.8% | 1974 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00836 | -32.8% | 0.2737% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00174 | 151.2% | -0.2630% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00174 | 130.0% | 0.2261% | 1.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00431 | 51.7% | 0.2226% | 1.8% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00756 | -27.6% | -0.2083% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00118 | 170.8% | 0.2019% | 1.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00197 | 91.1% | 0.1794% | 1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00185 | -92.8% | 0.1718% | 1.4% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00144 | 114.4% | -0.1646% | -1.4% |  |
| 2012-02-23 | GTI@2004-01-02 | GTI | -0.01162 | -14.1% | 0.1635% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.90% against 0.89%).
- Against the market: long side 1.46% a year (Sharpe 0.81), short side -0.58% (Sharpe -0.35; positive = its names lagged the market); long share 167%. Raw: long 9.33%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.16% | -0.17 | 0.31 |
| mid | 62% | 0.55% | 0.57 | 0.32 |
| high | 56% | 0.49% | 0.56 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.065% | 7.3% | 442 |
| NVCR@2015-10-02 | NVCR | 0.063% | 7.1% | 1051 |
| LE@2014-04-07 | LE | 0.054% | 6.1% | 1653 |
| GPAC@2015-10-29 | PRPL | 0.050% | 5.7% | 442 |
| CHS@2004-01-02 | CHS | 0.049% | 5.5% | 1822 |
| GPS@2004-01-02 | GPS | -0.046% | -5.2% | 2517 |
| YELP@2012-03-02 | YELP | 0.046% | 5.2% | 1973 |
| STMP@2004-01-02 |  | -0.046% | -5.2% | 2072 |
| SPWRA@2008-09-30 | SPWR | 0.046% | 5.2% | 2205 |
| CLF@2004-01-02 | CLF | -0.045% | -5.1% | 2079 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00551 | 51.7% | 0.2846% | 3.2% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00799 | -32.8% | 0.2616% | 3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00156 | 151.2% | -0.2363% | -2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00160 | 130.0% | 0.2078% | 2.3% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00718 | -27.6% | -0.1978% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00115 | 170.8% | 0.1957% | 2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00188 | 91.1% | 0.1715% | 1.9% |  |
| 2012-01-17 | RRD@2004-03-01 | RRD | 0.01007 | -15.8% | -0.1593% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00169 | -92.8% | 0.1566% | 1.8% | yes |
| 2012-02-22 | CHS@2004-01-02 | CHS | 0.00915 | 16.6% | 0.1521% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.51 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **48,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
