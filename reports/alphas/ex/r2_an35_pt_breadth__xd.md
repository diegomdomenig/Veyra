# r2_an35_pt_breadth__xd

As main with the direction pt_dir, else the sign of the base-chain target change (new target against the broker's previous one, |ln ratio| >= 0.01).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 16% / 28% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 46% |
| event IC (scored names only), mean / t-stat | 0.0085 / 4.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.34 |
| residual Sharpe after momentum and reversal | 0.43 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.43 |
| rank IC x 100 | 0.34 | 0.49 |
| IC t-stat | 3.30 | 3.98 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.07 |
| Sharpe, gross, best-net half-life | 0.53 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.43** | 0.68 | 0.00 | 0.81 |
| unsmoothed (h0) | 0.47 | 0.41 | 0.48 | -0.07 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.16 | 0.04 | -0.03 | -0.04 | 0.84 | -0.03 | 0.37 | 0.20 | -0.39 | -0.34 | -0.30 | -0.26 | 0.28 | 0.79 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.47 | -0.18% | 1.25% | 9.9% |
| 2 | -0.03 | 0.38 | -0.08% | 0.90% | 7.2% |
| 5 | 0.01 | 0.35 | 0.02% | 0.75% | 6.0% |
| 10 | 0.06 | 0.36 | 0.17% | 0.63% | 5.0% |
| 20 | 0.15 | 0.39 | 0.46% | 0.52% | 4.1% |
| 40 | 0.28 | 0.48 | 0.92% | 0.42% | 3.3% |
| 60 | 0.35 | 0.53 | 1.19% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.33 | 0.34 | 0.33 | 0.33 | 0.34 | 0.33 | 0.32 | 0.30 | 0.29 | 0.30 | 0.27 | 0.30 | 0.30 | 0.32 | 0.32 | 0.34 | 0.33 | 0.33 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.19 | -0.02 | -0.05 | -0.70 | 0.19 | -0.02 |
| 2013 | 0.78 | 1.46 | 1.19 | 1.95 | 1.18 | 1.46 | 1.19 |
| 2014 | 0.16 | 0.86 | 0.54 | 1.43 | 0.65 | 0.86 | 0.54 |
| 2015 | 0.27 | 0.98 | 0.76 | 1.22 | 0.60 | 0.98 | 0.76 |
| 2016 | -0.18 | -0.96 | -1.22 | -1.54 | -2.21 | -0.96 | -1.22 |
| 2017 | -0.24 | 0.90 | 0.64 | 1.33 | 0.74 | 0.90 | 0.64 |
| 2018 | 0.57 | 1.02 | 0.83 | 0.74 | 0.17 | 1.02 | 0.83 |
| 2019 | 0.18 | -0.80 | -0.97 | -0.60 | -1.10 | -0.80 | -0.97 |
| 2020 | 0.65 | 0.62 | 0.50 | 0.18 | -0.16 | 0.62 | 0.50 |
| 2021 | 1.02 | 1.52 | 1.36 | 0.93 | 0.45 | 1.52 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -51% of the gross P&L (16% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.76% against 1.82%).
- Against the market: long side 1.23% a year (Sharpe 0.55), short side 0.60% (Sharpe 0.34; positive = its names lagged the market); long share 67%. Raw: long 9.09%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.20% | 0.27 | 0.18 |
| mid | 33% | 0.59% | 0.49 | 0.32 |
| high | 57% | 1.03% | 0.42 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.075% | 4.1% | 40 |
| SQ@2015-11-19 | SQ | 0.073% | 4.0% | 1279 |
| SHOP@2015-05-21 | SHOP | 0.067% | 3.7% | 1407 |
| NFLX@2004-01-02 | NFLX | 0.066% | 3.6% | 2517 |
| AMD@2004-01-02 | AMD | 0.062% | 3.4% | 1532 |
| ESPR@2013-06-26 | ESPR | 0.060% | 3.3% | 1762 |
| NVDA@2004-01-02 | NVDA | 0.059% | 3.3% | 2517 |
| ZYNE@2015-08-05 | ZYNE | -0.054% | -3.0% | 632 |
| AMZN@2004-01-02 | AMZN | 0.053% | 2.9% | 2517 |
| FB@2012-05-18 | FB | 0.050% | 2.8% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00507 | 140.1% | 0.7102% | 3.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00451 | 72.7% | 0.3276% | 1.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00426 | 71.9% | -0.3061% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00192 | 145.0% | 0.2780% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2479% | -1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00215 | 97.6% | -0.2101% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00185 | 112.4% | -0.2084% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00212 | 87.7% | -0.1859% | -1.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00231 | 78.6% | -0.1820% | -1.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00349 | 50.0% | -0.1746% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -9% of the gross P&L (14% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.24% against 1.33%).
- Against the market: long side 1.09% a year (Sharpe 0.56), short side 0.22% (Sharpe 0.13; positive = its names lagged the market); long share 83%. Raw: long 8.97%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.12% | 0.17 | 0.15 |
| mid | 31% | 0.41% | 0.36 | 0.30 |
| high | 60% | 0.79% | 0.38 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.091% | 6.9% | 2123 |
| NFLX@2004-01-02 | NFLX | 0.089% | 6.8% | 2505 |
| NVDA@2004-01-02 | NVDA | 0.087% | 6.6% | 2493 |
| ZYNE@2015-08-05 | ZYNE | -0.072% | -5.4% | 481 |
| FSLR@2006-11-17 | FSLR | 0.066% | 5.0% | 2291 |
| AMD@2004-01-02 | AMD | 0.065% | 4.9% | 1525 |
| KITE@2014-06-20 |  | 0.059% | 4.5% | 543 |
| SHOP@2015-05-21 | SHOP | 0.054% | 4.1% | 1353 |
| FL@2004-01-02 | FL | 0.053% | 4.0% | 2290 |
| WLL@2004-01-02 | WLL | 0.052% | 3.9% | 1992 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.01103 | 51.7% | 0.5705% | 4.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01008 | 52.5% | -0.5291% | -4.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00331 | 140.1% | 0.4632% | 3.5% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01166 | -34.1% | -0.3975% | -3.0% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01260 | 28.0% | 0.3527% | 2.7% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01181 | 22.9% | -0.2700% | -2.0% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.00959 | -27.9% | 0.2677% | 2.0% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00728 | -35.5% | 0.2586% | 2.0% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01232 | 20.8% | 0.2562% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00225 | 112.4% | -0.2526% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.36 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **92,591**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
