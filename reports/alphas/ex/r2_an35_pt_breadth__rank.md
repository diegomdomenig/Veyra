# r2_an35_pt_breadth__rank

As main with the rank transform.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 16% / 25% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0087 / 4.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.40 |
| residual Sharpe after momentum and reversal | 0.45 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.44 |
| rank IC x 100 | 0.32 | 0.47 |
| IC t-stat | 3.02 | 3.89 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.22 |
| Sharpe, gross, best-net half-life | 0.55 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.45** | 0.65 | 0.01 | 0.80 |
| unsmoothed (h0) | 0.52 | 0.47 | 0.44 | -0.07 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.15 | 0.05 | -0.03 | -0.04 | 0.83 | -0.03 | 0.36 | 0.20 | -0.39 | -0.33 | -0.30 | -0.25 | 0.28 | 0.77 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.52 | -0.10% | 1.24% | 9.9% |
| 2 | -0.00 | 0.42 | -0.00% | 0.90% | 7.2% |
| 5 | 0.02 | 0.39 | 0.06% | 0.75% | 6.0% |
| 10 | 0.07 | 0.38 | 0.19% | 0.64% | 5.0% |
| 20 | 0.15 | 0.41 | 0.46% | 0.52% | 4.1% |
| 40 | 0.28 | 0.49 | 0.90% | 0.42% | 3.3% |
| 60 | 0.36 | 0.55 | 1.18% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.32 | 0.32 | 0.33 | 0.34 | 0.32 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.29 | 0.29 | 0.32 | 0.33 | 0.33 | 0.32 | 0.30 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.13 | -0.09 | -0.19 | -0.87 | 0.13 | -0.09 |
| 2013 | 0.76 | 1.51 | 1.22 | 2.14 | 1.31 | 1.51 | 1.22 |
| 2014 | 0.05 | 1.10 | 0.76 | 1.49 | 0.69 | 1.10 | 0.76 |
| 2015 | 0.34 | 1.06 | 0.83 | 1.48 | 0.82 | 1.06 | 0.83 |
| 2016 | -0.19 | -0.92 | -1.20 | -1.50 | -2.21 | -0.92 | -1.20 |
| 2017 | -0.37 | 0.72 | 0.47 | 1.29 | 0.75 | 0.72 | 0.47 |
| 2018 | 0.58 | 1.11 | 0.91 | 0.78 | 0.20 | 1.11 | 0.91 |
| 2019 | 0.24 | -0.64 | -0.82 | -0.56 | -1.07 | -0.64 | -0.82 |
| 2020 | 0.57 | 0.51 | 0.39 | 0.03 | -0.34 | 0.51 | 0.39 |
| 2021 | 0.95 | 1.53 | 1.37 | 1.16 | 0.66 | 1.53 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -42% of the gross P&L (16% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.71% against 1.81%).
- Against the market: long side 1.18% a year (Sharpe 0.54), short side 0.63% (Sharpe 0.39; positive = its names lagged the market); long share 65%. Raw: long 9.05%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.18% | 0.25 | 0.18 |
| mid | 36% | 0.65% | 0.55 | 0.32 |
| high | 54% | 0.99% | 0.42 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.068% | 3.8% | 1279 |
| NVDA@2004-01-02 | NVDA | 0.064% | 3.5% | 2517 |
| INHX@2004-06-04 |  | 0.062% | 3.4% | 40 |
| AMD@2004-01-02 | AMD | 0.061% | 3.4% | 1532 |
| ESPR@2013-06-26 | ESPR | 0.055% | 3.0% | 1762 |
| NFLX@2004-01-02 | NFLX | 0.053% | 3.0% | 2517 |
| RNG@2013-09-27 | RNG | 0.052% | 2.9% | 1616 |
| ZYNE@2015-08-05 | ZYNE | -0.052% | -2.9% | 632 |
| SHOP@2015-05-21 | SHOP | 0.051% | 2.8% | 1407 |
| RXDX@2014-03-14 |  | 0.048% | 2.6% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00419 | 140.1% | 0.5873% | 3.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00573 | 72.7% | 0.4164% | 2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00195 | 145.0% | 0.2826% | 1.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00331 | 71.9% | -0.2382% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00133 | 171.6% | -0.2285% | -1.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00255 | 78.6% | -0.2002% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00184 | 97.6% | -0.1801% | -1.0% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00482 | -35.5% | 0.1711% | 0.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00221 | 74.6% | -0.1646% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00184 | 87.7% | -0.1617% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -7% of the gross P&L (13% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.30% against 1.39%).
- Against the market: long side 1.19% a year (Sharpe 0.62), short side 0.19% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 9.07%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.18% | 0.25 | 0.15 |
| mid | 29% | 0.41% | 0.36 | 0.30 |
| high | 58% | 0.81% | 0.40 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.091% | 6.5% | 2493 |
| NFLX@2004-01-02 | NFLX | 0.084% | 6.0% | 2505 |
| ZYNE@2015-08-05 | ZYNE | -0.079% | -5.7% | 481 |
| KITE@2014-06-20 |  | 0.068% | 4.9% | 543 |
| AMD@2004-01-02 | AMD | 0.068% | 4.9% | 1525 |
| SOLR@2008-07-24 |  | 0.058% | 4.2% | 442 |
| FSLR@2006-11-17 | FSLR | 0.057% | 4.1% | 2291 |
| FL@2004-01-02 | FL | 0.056% | 4.0% | 2290 |
| MNK@2013-07-01 | MNK | 0.054% | 3.9% | 1009 |
| FRED@2004-01-02 | FRED | 0.048% | 3.5% | 662 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01229 | 52.5% | -0.6452% | -4.6% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01309 | -34.1% | -0.4460% | -3.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01448 | 28.0% | 0.4055% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00280 | 140.1% | 0.3921% | 2.8% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00956 | -35.5% | 0.3395% | 2.4% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01193 | -27.9% | 0.3331% | 2.4% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01391 | 22.9% | -0.3180% | -2.3% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01368 | 20.8% | 0.2843% | 2.0% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01360 | -20.4% | -0.2770% | -2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00286 | -92.8% | 0.2649% | 1.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.34 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **92,549**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
