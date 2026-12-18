# r2_fc12_expected_sue_next__rev

F from seasonal revenue surprises (FC12 f), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.50 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 15% / 11% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.76 |
| IC t-stat (Newey-West, 10 lags) | 5.09 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0106 / 5.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.43 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.45 | 0.24 |
| residual Sharpe after momentum and reversal | 0.50 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.47 |
| rank IC x 100 | 0.37 | 0.38 |
| IC t-stat | 5.09 | 4.65 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.70 |
| Sharpe, gross, best-net half-life | 0.60 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.21 |
| best-net half-life | 40 | 60 |
| style R² | 0.70 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.65 | **0.50** | 0.40 | 0.03 | 0.50 |
| unsmoothed (h0) | 0.45 | 0.34 | 0.38 | 0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.18 | 0.05 | -0.04 | 0.08 | 0.62 | -0.06 | 0.49 | 0.09 | -0.42 | -0.41 | -0.27 | -0.32 | 0.58 | 0.70 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.45 | -1.71% | 4.03% | 32.0% |
| 2 | -0.16 | 0.36 | -0.81% | 2.42% | 19.2% |
| 5 | 0.06 | 0.54 | 0.20% | 1.45% | 11.5% |
| 10 | 0.20 | 0.60 | 0.55% | 0.86% | 6.8% |
| 20 | 0.35 | 0.65 | 0.89% | 0.52% | 4.2% |
| 40 | 0.35 | 0.60 | 0.89% | 0.39% | 3.1% |
| 60 | 0.34 | 0.58 | 0.88% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.30 | 0.28 | 0.25 | 0.25 | 0.23 | 0.28 | 0.25 | 0.25 | 0.29 | 0.28 | 0.22 | 0.25 | 0.22 | 0.23 | 0.19 | 0.19 | 0.19 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.11 | 0.77 | 0.32 | -0.66 | 0.95 | 0.63 |
| 2013 | 0.12 | 0.11 | -0.41 | -0.01 | -1.07 | -0.05 | -0.50 |
| 2014 | 0.36 | 1.75 | 1.18 | 2.35 | 1.34 | 1.52 | 1.05 |
| 2015 | 0.67 | 2.22 | 1.88 | 2.62 | 1.74 | 2.11 | 1.83 |
| 2016 | -0.16 | -1.75 | -2.05 | -1.67 | -2.45 | -1.55 | -1.80 |
| 2017 | 0.74 | 2.71 | 2.35 | 2.25 | 1.46 | 2.43 | 2.13 |
| 2018 | 0.54 | 1.28 | 0.88 | 1.68 | 0.87 | 1.23 | 0.91 |
| 2019 | 0.45 | -0.46 | -0.82 | -0.77 | -1.47 | -0.37 | -0.68 |
| 2020 | 0.56 | 0.41 | 0.23 | -0.23 | -0.74 | 0.53 | 0.38 |
| 2021 | 0.21 | 0.76 | 0.48 | -0.68 | -1.32 | 0.60 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.65

- Top 1% of name-days: -18% of the gross P&L (15% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.79% against 1.66%).
- Against the market: long side 1.22% a year (Sharpe 0.71), short side 0.44% (Sharpe 0.30; positive = its names lagged the market); long share 74%. Raw: long 9.09%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.29% | 0.28 | 0.28 |
| mid | 74% | 1.22% | 1.03 | 0.32 |
| high | 9% | 0.15% | 0.12 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JCP@2004-01-02 | JCP | 0.095% | 5.7% | 1385 |
| ANR@2005-02-15 | ANR | -0.073% | -4.4% | 564 |
| CSC@2004-01-02 |  | -0.059% | -3.6% | 1340 |
| CPE@2004-01-02 | CPE | 0.053% | 3.2% | 230 |
| LE@2014-04-07 | LE | 0.044% | 2.7% | 1421 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 2.6% | 2205 |
| FST@2004-01-02 | FST | 0.042% | 2.5% | 398 |
| SGMS@2004-01-02 | SGMS | -0.042% | -2.5% | 2381 |
| FTNT@2009-11-18 | FTNT | 0.040% | 2.4% | 2140 |
| KMRT@2004-01-02 | SHLD | 0.040% | 2.4% | 1347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00201 | 120.1% | 0.2414% | 1.5% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.01088 | -19.7% | 0.2145% | 1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00285 | 68.6% | -0.1959% | -1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00208 | 87.7% | -0.1821% | -1.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00377 | 47.2% | -0.1778% | -1.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00401 | 43.1% | 0.1726% | 1.0% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.00815 | 18.5% | -0.1512% | -0.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00159 | 92.5% | 0.1470% | 0.9% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00237 | 61.5% | -0.1455% | -0.9% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | -0.00323 | -43.5% | 0.1405% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -30% of the gross P&L (29% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.92% against 2.55%).
- Against the market: long side 1.93% a year (Sharpe 0.43), short side 0.56% (Sharpe 0.13; positive = its names lagged the market); long share 78%. Raw: long 9.44%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.87% | 0.24 | 0.25 |
| mid | 59% | 1.51% | 0.44 | 0.28 |
| high | 7% | 0.17% | 0.06 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.555% | 21.8% | 361 |
| RH@2012-11-02 | RH | 0.402% | 15.8% | 456 |
| HOME@2016-08-04 | HOME | -0.336% | -13.2% | 149 |
| MOV@2004-01-02 | MOV | -0.312% | -12.2% | 490 |
| KBH@2004-01-02 | KBH | -0.310% | -12.2% | 348 |
| VNCE@2013-11-22 | VNCE | 0.290% | 11.4% | 33 |
| CMN@2004-01-02 | CMD | 0.288% | 11.3% | 380 |
| NAV@2004-01-02 | NAV | -0.280% | -11.0% | 502 |
| HQY@2014-07-31 | HQY | 0.267% | 10.5% | 356 |
| CMTL@2004-01-02 | CMTL | 0.260% | 10.2% | 530 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.01561 | 124.5% | -1.9431% | -7.6% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | -0.04037 | -43.5% | 1.7549% | 6.9% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.04118 | -40.8% | -1.6802% | -6.6% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.04079 | -41.1% | 1.6766% | 6.6% |  |
| 2019-08-30 | ULTA@2007-10-25 | ULTA | 0.04952 | -29.6% | -1.4635% | -5.7% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.02460 | -57.2% | -1.4065% | -5.5% |  |
| 2018-06-12 | LE@2014-04-07 | LE | 0.05068 | 27.2% | 1.3802% | 5.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.01757 | 76.6% | 1.3454% | 5.3% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.03793 | -34.4% | 1.3028% | 5.1% |  |
| 2021-12-07 | HQY@2014-07-31 | HQY | -0.05248 | -24.6% | 1.2909% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.48 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **61,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
