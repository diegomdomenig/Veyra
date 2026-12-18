# r2_fc8_profit_trend__lvl_ols

Mean of the centred ranks of the gross-profitability level and the plain 8-quarter slope (__ols8).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.04 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.03 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 5.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.57% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.49 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.88 | 0.43 |
| residual Sharpe after momentum and reversal | 1.04 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.50 |
| rank IC x 100 | 0.61 | 0.61 |
| IC t-stat | 5.27 | 4.48 |
| P&L t-stat, gross, unsmoothed | 2.71 | 1.31 |
| Sharpe, gross, best-net half-life | 1.02 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.30 |
| best-net half-life | 60 | 20 |
| style R² | 0.42 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.02 | **1.04** | 0.25 | -0.04 | 0.30 |
| unsmoothed (h0) | 0.88 | 0.90 | 0.28 | -0.04 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.20 | 0.01 | 0.03 | 0.06 | -0.06 | 0.47 | 0.07 | 0.36 | 0.07 | -0.26 | -0.42 | -0.15 | -0.32 | 0.32 | 0.42 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.88 | 1.18% | 0.41% | 3.2% |
| 2 | 0.60 | 0.89 | 1.25% | 0.34% | 2.7% |
| 5 | 0.66 | 0.93 | 1.36% | 0.32% | 2.5% |
| 10 | 0.70 | 0.97 | 1.46% | 0.31% | 2.4% |
| 20 | 0.75 | 1.01 | 1.55% | 0.29% | 2.3% |
| 40 | 0.76 | 1.02 | 1.56% | 0.28% | 2.3% |
| 60 | 0.76 | 1.02 | 1.57% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.59 | 0.59 | 0.58 | 0.59 | 0.58 | 0.59 | 0.59 | 0.59 | 0.58 | 0.59 | 0.58 | 0.59 | 0.58 | 0.58 | 0.59 | 0.60 | 0.60 | 0.59 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | -0.09 | -0.43 | 0.18 | -0.25 | -0.22 | -0.56 |
| 2013 | 0.05 | 0.29 | -0.07 | 0.37 | -0.08 | 0.21 | -0.14 |
| 2014 | 0.94 | 3.08 | 2.77 | 2.52 | 2.10 | 3.00 | 2.70 |
| 2015 | 1.13 | 1.80 | 1.54 | 1.40 | 1.08 | 1.92 | 1.67 |
| 2016 | -0.10 | -0.88 | -1.09 | -0.89 | -1.15 | -0.95 | -1.15 |
| 2017 | 1.09 | 1.08 | 0.82 | 1.22 | 0.90 | 1.05 | 0.79 |
| 2018 | 1.11 | 2.41 | 2.15 | 2.46 | 2.14 | 2.44 | 2.19 |
| 2019 | -0.01 | -0.34 | -0.64 | -0.59 | -0.94 | -0.29 | -0.59 |
| 2020 | 0.09 | 0.78 | 0.55 | 0.05 | -0.20 | 0.94 | 0.70 |
| 2021 | 1.23 | 2.48 | 2.26 | 2.92 | 2.64 | 2.34 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.02

- Top 1% of name-days: -4% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 2.08% against 2.09%).
- Against the market: long side 1.96% a year (Sharpe 1.03), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 94%. Raw: long 9.83%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.73% | 0.70 | 0.30 |
| mid | 48% | 1.02% | 1.01 | 0.32 |
| high | 17% | 0.35% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.060% | 2.9% | 442 |
| MED@2004-01-02 | MED | 0.060% | 2.9% | 2113 |
| STRP@2013-08-01 |  | -0.052% | -2.5% | 565 |
| CROX@2006-02-08 | CROX | 0.049% | 2.4% | 2121 |
| CEY@2004-01-02 | FIS | -0.048% | -2.3% | 2517 |
| MU@2004-01-02 | MU | -0.048% | -2.3% | 2308 |
| DDS@2004-01-02 | DDS | 0.047% | 2.3% | 2460 |
| AKN@2004-11-24 | AKRX | 0.047% | 2.2% | 1357 |
| IMMU@2004-01-02 |  | -0.046% | -2.2% | 926 |
| RUBI@2014-04-02 | MGNI | 0.046% | 2.2% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00223 | 151.2% | -0.3365% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00267 | -92.8% | 0.2478% | 1.2% | yes |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00867 | -27.6% | -0.2390% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00167 | 112.4% | 0.1877% | 0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00204 | 91.1% | 0.1855% | 0.9% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00562 | -32.5% | -0.1826% | -0.9% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.00977 | 18.5% | -0.1812% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00097 | 172.2% | -0.1676% | -0.8% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | 0.00545 | -29.8% | -0.1625% | -0.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00235 | 68.6% | -0.1612% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.84% against 1.84%).
- Against the market: long side 1.86% a year (Sharpe 0.97), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.73%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.58% | 0.57 | 0.30 |
| mid | 45% | 0.82% | 0.82 | 0.32 |
| high | 24% | 0.44% | 0.44 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | 0.059% | 3.2% | 442 |
| MED@2004-01-02 | MED | 0.054% | 2.9% | 2113 |
| LE@2014-04-07 | LE | 0.050% | 2.7% | 1653 |
| MDR@2004-01-02 | MDR | 0.046% | 2.5% | 1435 |
| STRP@2013-08-01 |  | -0.046% | -2.5% | 565 |
| ETSY@2015-04-16 | ETSY | 0.044% | 2.4% | 1219 |
| HRS@2004-01-02 | LHX | -0.044% | -2.4% | 2517 |
| NVCR@2015-10-02 | NVCR | 0.044% | 2.4% | 1051 |
| IDXX@2004-01-02 | IDXX | 0.043% | 2.4% | 2377 |
| LOGI@2004-01-02 | LOGI | 0.043% | 2.3% | 2413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00212 | 151.2% | -0.3200% | -1.7% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.00816 | -27.6% | -0.2249% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00239 | -92.8% | 0.2218% | 1.2% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00196 | 91.1% | 0.1783% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00152 | 112.4% | 0.1707% | 0.9% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.00917 | 18.5% | -0.1699% | -0.9% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | 0.00570 | -29.8% | -0.1698% | -0.9% |  |
| 2012-07-26 | QSII@2004-01-02 | QSII | 0.00521 | -32.5% | -0.1695% | -0.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00288 | 51.7% | 0.1487% | 0.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00216 | 68.6% | -0.1482% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.77 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **48,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
