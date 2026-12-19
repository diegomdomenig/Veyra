# r2_an35_pt_breadth__ew

As main with exponentially weighted counts (half-life 21 sessions, each broker's latest item, kernel cut at 126 sessions).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 15% / 31% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.21% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.24 |
| residual Sharpe after momentum and reversal | 0.45 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.41 |
| rank IC x 100 | 0.32 | 0.51 |
| IC t-stat | 3.08 | 3.98 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.77 |
| Sharpe, gross, best-net half-life | 0.54 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.45** | 0.66 | 0.00 | 0.80 |
| unsmoothed (h0) | 0.39 | 0.30 | 0.50 | -0.09 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.15 | 0.04 | -0.02 | -0.05 | 0.84 | -0.03 | 0.37 | 0.20 | -0.39 | -0.34 | -0.29 | -0.26 | 0.28 | 0.78 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.39 | -0.12% | 0.96% | 7.6% |
| 2 | 0.02 | 0.36 | 0.07% | 0.70% | 5.6% |
| 5 | 0.08 | 0.37 | 0.23% | 0.59% | 4.7% |
| 10 | 0.14 | 0.39 | 0.41% | 0.50% | 4.0% |
| 20 | 0.21 | 0.43 | 0.66% | 0.42% | 3.4% |
| 40 | 0.31 | 0.50 | 1.02% | 0.37% | 2.9% |
| 60 | 0.37 | 0.54 | 1.23% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.32 | 0.33 | 0.34 | 0.34 | 0.33 | 0.34 | 0.32 | 0.33 | 0.33 | 0.33 | 0.32 | 0.33 | 0.34 | 0.35 | 0.36 | 0.35 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.16 | -0.05 | -0.08 | -0.65 | 0.16 | -0.05 |
| 2013 | 0.87 | 1.34 | 1.07 | 2.24 | 1.61 | 1.34 | 1.07 |
| 2014 | 0.38 | 1.10 | 0.78 | 1.48 | 0.82 | 1.10 | 0.78 |
| 2015 | 0.32 | 1.17 | 0.96 | 1.40 | 0.90 | 1.17 | 0.96 |
| 2016 | -0.12 | -0.66 | -0.91 | -1.14 | -1.69 | -0.66 | -0.91 |
| 2017 | -0.48 | 0.54 | 0.30 | 0.55 | 0.13 | 0.54 | 0.30 |
| 2018 | 0.30 | 0.94 | 0.76 | 0.62 | 0.18 | 0.94 | 0.76 |
| 2019 | 0.10 | -0.60 | -0.77 | -0.66 | -1.09 | -0.60 | -0.77 |
| 2020 | 0.63 | 0.60 | 0.48 | -0.05 | -0.32 | 0.60 | 0.48 |
| 2021 | 1.02 | 1.40 | 1.24 | 0.82 | 0.41 | 1.40 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -62% of the gross P&L (15% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.74% against 1.82%).
- Against the market: long side 1.21% a year (Sharpe 0.55), short side 0.61% (Sharpe 0.36; positive = its names lagged the market); long share 67%. Raw: long 9.08%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.24% | 0.30 | 0.19 |
| mid | 26% | 0.47% | 0.42 | 0.31 |
| high | 61% | 1.11% | 0.44 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.071% | 3.9% | 40 |
| AMD@2004-01-02 | AMD | 0.069% | 3.8% | 1532 |
| SQ@2015-11-19 | SQ | 0.068% | 3.7% | 1279 |
| SHOP@2015-05-21 | SHOP | 0.064% | 3.5% | 1407 |
| NVDA@2004-01-02 | NVDA | 0.056% | 3.1% | 2517 |
| RNG@2013-09-27 | RNG | 0.053% | 2.9% | 1616 |
| AMZN@2004-01-02 | AMZN | 0.049% | 2.7% | 2517 |
| FB@2012-05-18 | FB | 0.048% | 2.6% | 2162 |
| NFLX@2004-01-02 | NFLX | 0.044% | 2.4% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.042% | 2.3% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00481 | 140.1% | 0.6739% | 3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00215 | 145.0% | 0.3115% | 1.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00332 | 71.9% | -0.2387% | -1.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00317 | 72.7% | 0.2307% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00124 | 171.6% | -0.2122% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00105 | 199.7% | 0.2089% | 1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00238 | 87.7% | -0.2086% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00067 | 295.4% | -0.1966% | -1.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00229 | 85.8% | -0.1964% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00174 | 97.6% | -0.1701% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -101% of the gross P&L (15% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.99% against 1.09%).
- Against the market: long side 0.94% a year (Sharpe 0.51), short side 0.14% (Sharpe 0.09; positive = its names lagged the market); long share 87%. Raw: long 8.81%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.07% | 0.10 | 0.17 |
| mid | 32% | 0.35% | 0.32 | 0.31 |
| high | 62% | 0.67% | 0.30 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.074% | 6.8% | 2517 |
| ZYNE@2015-08-05 | ZYNE | -0.072% | -6.6% | 632 |
| NFLX@2004-01-02 | NFLX | 0.061% | 5.6% | 2517 |
| AMD@2004-01-02 | AMD | 0.061% | 5.6% | 1532 |
| CWEI@2004-01-02 | CWEI | -0.051% | -4.7% | 1281 |
| AAPL@2004-01-02 | AAPL | 0.051% | 4.7% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.048% | 4.4% | 2512 |
| SQ@2015-11-19 | SQ | 0.048% | 4.4% | 1279 |
| INHX@2004-06-04 |  | 0.045% | 4.2% | 40 |
| MNK@2013-07-01 | MNK | 0.045% | 4.1% | 1295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00841 | 52.5% | -0.4414% | -4.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00308 | 140.1% | 0.4322% | 4.0% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00816 | -35.5% | 0.2898% | 2.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00379 | 73.9% | 0.2796% | 2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00189 | 130.4% | -0.2469% | -2.3% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.00686 | -34.1% | -0.2337% | -2.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.00768 | 28.0% | 0.2151% | 2.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00223 | -92.8% | 0.2071% | 1.9% | yes |
| 2017-11-02 | NWL@2004-01-02 | NWL | -0.00767 | -26.8% | 0.2057% | 1.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00233 | -87.3% | 0.2036% | 1.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.42 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **92,507**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
