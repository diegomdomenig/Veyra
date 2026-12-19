# r2_an35_pt_breadth__frac

As main with (R - C) / (R + C), no +2 shrinkage (0 when no live item has a direction).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 15% / 23% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0075 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.30% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.49 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.59 | 0.45 |
| residual Sharpe after momentum and reversal | 0.56 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.51 |
| rank IC x 100 | 0.32 | 0.47 |
| IC t-stat | 3.13 | 4.04 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.38 |
| Sharpe, gross, best-net half-life | 0.60 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.56** | 0.64 | 0.01 | 0.80 |
| unsmoothed (h0) | 0.59 | 0.58 | 0.43 | -0.07 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.15 | 0.04 | -0.03 | -0.03 | 0.84 | -0.04 | 0.35 | 0.21 | -0.38 | -0.33 | -0.29 | -0.25 | 0.27 | 0.78 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.59 | 0.09% | 1.23% | 9.7% |
| 2 | 0.05 | 0.48 | 0.13% | 0.90% | 7.2% |
| 5 | 0.06 | 0.43 | 0.17% | 0.76% | 6.0% |
| 10 | 0.10 | 0.42 | 0.28% | 0.64% | 5.1% |
| 20 | 0.19 | 0.46 | 0.57% | 0.53% | 4.2% |
| 40 | 0.33 | 0.54 | 1.02% | 0.43% | 3.4% |
| 60 | 0.40 | 0.60 | 1.30% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.33 | 0.34 | 0.33 | 0.34 | 0.32 | 0.29 | 0.29 | 0.27 | 0.26 | 0.25 | 0.26 | 0.26 | 0.29 | 0.30 | 0.31 | 0.30 | 0.29 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.13 | -0.11 | -0.33 | -1.03 | 0.13 | -0.11 |
| 2013 | 0.69 | 1.60 | 1.32 | 2.24 | 1.45 | 1.60 | 1.32 |
| 2014 | 0.05 | 0.97 | 0.62 | 1.46 | 0.67 | 0.97 | 0.62 |
| 2015 | 0.34 | 0.99 | 0.75 | 1.53 | 0.85 | 0.99 | 0.75 |
| 2016 | -0.19 | -0.88 | -1.16 | -1.45 | -2.16 | -0.88 | -1.16 |
| 2017 | -0.34 | 0.73 | 0.49 | 1.30 | 0.75 | 0.73 | 0.49 |
| 2018 | 0.55 | 1.17 | 0.96 | 0.84 | 0.24 | 1.17 | 0.96 |
| 2019 | 0.29 | -0.54 | -0.71 | -0.34 | -0.87 | -0.54 | -0.71 |
| 2020 | 0.73 | 0.65 | 0.53 | 0.43 | 0.08 | 0.65 | 0.53 |
| 2021 | 0.96 | 1.59 | 1.42 | 0.89 | 0.40 | 1.59 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -32% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.84% against 1.94%).
- Against the market: long side 1.11% a year (Sharpe 0.55), short side 0.84% (Sharpe 0.49; positive = its names lagged the market); long share 57%. Raw: long 8.97%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.19% | 0.24 | 0.21 |
| mid | 44% | 0.85% | 0.64 | 0.33 |
| high | 46% | 0.89% | 0.45 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.066% | 3.4% | 1762 |
| SQ@2015-11-19 | SQ | 0.063% | 3.2% | 1279 |
| AMD@2004-01-02 | AMD | 0.060% | 3.1% | 1532 |
| ZYNE@2015-08-05 | ZYNE | -0.056% | -2.9% | 632 |
| NVDA@2004-01-02 | NVDA | 0.054% | 2.8% | 2517 |
| INHX@2004-06-04 |  | 0.054% | 2.8% | 40 |
| NFLX@2004-01-02 | NFLX | 0.054% | 2.8% | 2517 |
| RXDX@2014-03-14 |  | 0.050% | 2.6% | 81 |
| RNG@2013-09-27 | RNG | 0.049% | 2.5% | 1616 |
| NAV@2004-01-02 |  | 0.049% | 2.5% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00366 | 140.1% | 0.5130% | 2.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00600 | 72.7% | 0.4360% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2819% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00172 | 145.0% | 0.2496% | 1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00222 | 97.6% | -0.2168% | -1.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00299 | 71.9% | -0.2147% | -1.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00260 | 78.6% | -0.2046% | -1.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00515 | -35.5% | 0.1827% | 0.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00322 | 52.5% | -0.1691% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00192 | 87.7% | -0.1681% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 15% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.48% against 1.57%).
- Against the market: long side 1.11% a year (Sharpe 0.63), short side 0.45% (Sharpe 0.26; positive = its names lagged the market); long share 71%. Raw: long 8.98%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.24% | 0.29 | 0.17 |
| mid | 35% | 0.55% | 0.44 | 0.32 |
| high | 50% | 0.79% | 0.45 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.081% | 5.2% | 2493 |
| ZYNE@2015-08-05 | ZYNE | -0.078% | -5.0% | 481 |
| NFLX@2004-01-02 | NFLX | 0.076% | 4.9% | 2505 |
| AMD@2004-01-02 | AMD | 0.071% | 4.5% | 1525 |
| KITE@2014-06-20 |  | 0.068% | 4.3% | 543 |
| SOLR@2008-07-24 |  | 0.062% | 4.0% | 442 |
| FL@2004-01-02 | FL | 0.058% | 3.7% | 2290 |
| FSLR@2006-11-17 | FSLR | 0.052% | 3.3% | 2291 |
| MNK@2013-07-01 | MNK | 0.050% | 3.2% | 1009 |
| FRED@2004-01-02 | FRED | 0.048% | 3.1% | 662 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01212 | 52.5% | -0.6365% | -4.1% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01324 | -34.1% | -0.4511% | -2.9% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01468 | 28.0% | 0.4111% | 2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00238 | 140.1% | 0.3336% | 2.1% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01172 | -27.9% | 0.3273% | 2.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00912 | -35.5% | 0.3238% | 2.1% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01375 | 22.9% | -0.3143% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00172 | 171.6% | -0.2950% | -1.9% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01382 | 20.8% | 0.2872% | 1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00306 | -92.8% | 0.2837% | 1.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.35 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **92,521**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
