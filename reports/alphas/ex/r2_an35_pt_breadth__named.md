# r2_an35_pt_breadth__named

As main on named brokers only (anonymous rows dropped: the 2021-Q2 format change).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 16% / 28% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 46% |
| event IC (scored names only), mean / t-stat | 0.0087 / 4.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.13% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.31 |
| residual Sharpe after momentum and reversal | 0.39 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.42 |
| rank IC x 100 | 0.30 | 0.43 |
| IC t-stat | 2.92 | 3.54 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.96 |
| Sharpe, gross, best-net half-life | 0.52 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.39** | 0.66 | 0.01 | 0.79 |
| unsmoothed (h0) | 0.43 | 0.35 | 0.46 | -0.07 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.16 | 0.04 | -0.03 | -0.04 | 0.83 | -0.03 | 0.36 | 0.20 | -0.39 | -0.33 | -0.29 | -0.25 | 0.28 | 0.77 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.43 | -0.31% | 1.28% | 10.1% |
| 2 | -0.05 | 0.36 | -0.14% | 0.92% | 7.3% |
| 5 | -0.01 | 0.34 | -0.04% | 0.76% | 6.1% |
| 10 | 0.05 | 0.35 | 0.14% | 0.64% | 5.1% |
| 20 | 0.14 | 0.39 | 0.44% | 0.52% | 4.1% |
| 40 | 0.27 | 0.47 | 0.87% | 0.42% | 3.3% |
| 60 | 0.33 | 0.52 | 1.13% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.31 | 0.33 | 0.33 | 0.33 | 0.33 | 0.31 | 0.29 | 0.26 | 0.26 | 0.27 | 0.25 | 0.28 | 0.28 | 0.31 | 0.32 | 0.34 | 0.33 | 0.33 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.27 | 0.05 | -0.14 | -0.79 | 0.27 | 0.05 |
| 2013 | 0.74 | 1.47 | 1.20 | 2.02 | 1.25 | 1.47 | 1.20 |
| 2014 | 0.09 | 1.08 | 0.74 | 1.57 | 0.78 | 1.08 | 0.74 |
| 2015 | 0.22 | 1.03 | 0.79 | 1.46 | 0.80 | 1.03 | 0.79 |
| 2016 | -0.23 | -1.01 | -1.29 | -1.82 | -2.52 | -1.01 | -1.29 |
| 2017 | -0.38 | 0.43 | 0.18 | 0.85 | 0.29 | 0.43 | 0.18 |
| 2018 | 0.55 | 1.03 | 0.84 | 0.64 | 0.06 | 1.03 | 0.84 |
| 2019 | 0.24 | -0.72 | -0.89 | -0.53 | -1.04 | -0.72 | -0.89 |
| 2020 | 0.62 | 0.58 | 0.46 | 0.16 | -0.18 | 0.58 | 0.46 |
| 2021 | 0.97 | 1.51 | 1.35 | 0.95 | 0.47 | 1.51 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -50% of the gross P&L (16% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.69% against 1.76%).
- Against the market: long side 1.10% a year (Sharpe 0.50), short side 0.67% (Sharpe 0.38; positive = its names lagged the market); long share 62%. Raw: long 8.96%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.19% | 0.26 | 0.18 |
| mid | 31% | 0.55% | 0.46 | 0.31 |
| high | 58% | 1.02% | 0.42 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.084% | 4.8% | 40 |
| SQ@2015-11-19 | SQ | 0.083% | 4.7% | 1279 |
| AMD@2004-01-02 | AMD | 0.062% | 3.5% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.057% | 3.3% | 2517 |
| ZYNE@2015-08-05 | ZYNE | -0.057% | -3.2% | 632 |
| ESPR@2013-06-26 | ESPR | 0.054% | 3.1% | 1762 |
| RNG@2013-09-27 | RNG | 0.053% | 3.0% | 1616 |
| NFLX@2004-01-02 | NFLX | 0.053% | 3.0% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.051% | 2.9% | 1407 |
| NAV@2004-01-02 |  | 0.049% | 2.8% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00574 | 140.1% | 0.8037% | 4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00199 | 145.0% | 0.2892% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00149 | 171.6% | -0.2551% | -1.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00336 | 71.9% | -0.2419% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00244 | 87.7% | -0.2144% | -1.2% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00390 | 52.5% | -0.2048% | -1.2% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00575 | -35.5% | 0.2041% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00189 | 97.6% | -0.1844% | -1.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00361 | 50.0% | -0.1808% | -1.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00240 | 74.6% | -0.1788% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -25% of the gross P&L (14% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.13% against 1.22%).
- Against the market: long side 1.09% a year (Sharpe 0.55), short side 0.12% (Sharpe 0.07; positive = its names lagged the market); long share 90%. Raw: long 8.97%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.15% | 0.20 | 0.15 |
| mid | 30% | 0.37% | 0.31 | 0.30 |
| high | 58% | 0.70% | 0.33 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.099% | 8.1% | 2463 |
| KITE@2014-06-20 |  | 0.099% | 8.1% | 521 |
| ZYNE@2015-08-05 | ZYNE | -0.088% | -7.2% | 319 |
| NVDA@2004-01-02 | NVDA | 0.075% | 6.2% | 2461 |
| FL@2004-01-02 | FL | 0.072% | 5.9% | 2196 |
| FSLR@2006-11-17 | FSLR | 0.061% | 5.0% | 2278 |
| SOLR@2008-07-24 |  | 0.059% | 4.9% | 414 |
| INHX@2004-06-04 |  | 0.054% | 4.4% | 40 |
| FRED@2004-01-02 | FRED | 0.053% | 4.4% | 517 |
| AMD@2004-01-02 | AMD | 0.052% | 4.3% | 1400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01400 | 52.5% | -0.7352% | -6.0% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01895 | 28.0% | 0.5305% | 4.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00366 | 140.1% | 0.5125% | 4.2% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01458 | -27.9% | 0.4072% | 3.3% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01736 | 22.9% | -0.3967% | -3.3% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01089 | -35.5% | 0.3867% | 3.2% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01716 | 20.8% | 0.3567% | 2.9% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01685 | -20.4% | -0.3432% | -2.8% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | -0.01144 | -26.8% | 0.3068% | 2.5% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.01410 | 21.2% | -0.2992% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.30 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **92,563**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
