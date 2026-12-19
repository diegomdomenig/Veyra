# r2_an35_pt_breadth__e

As main with each item's signed direction e: the rating change (upgrade +1, downgrade -1), else pt_dir.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 14% / 21% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 27% |
| event IC (scored names only), mean / t-stat | 0.0059 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.41 |
| residual Sharpe after momentum and reversal | 0.58 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.57 |
| rank IC x 100 | 0.36 | 0.49 |
| IC t-stat | 4.12 | 4.74 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.32 |
| Sharpe, gross, best-net half-life | 0.66 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.70 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.58** | 0.53 | 0.03 | 0.71 |
| unsmoothed (h0) | 0.53 | 0.46 | 0.36 | -0.05 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.10 | 0.15 | 0.04 | -0.02 | -0.05 | 0.79 | -0.08 | 0.34 | 0.17 | -0.39 | -0.30 | -0.27 | -0.23 | 0.28 | 0.70 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.53 | -0.28% | 1.26% | 10.0% |
| 2 | -0.03 | 0.47 | -0.06% | 0.91% | 7.2% |
| 5 | 0.08 | 0.51 | 0.18% | 0.75% | 6.0% |
| 10 | 0.18 | 0.55 | 0.42% | 0.63% | 5.0% |
| 20 | 0.28 | 0.59 | 0.71% | 0.52% | 4.1% |
| 40 | 0.39 | 0.64 | 1.06% | 0.42% | 3.4% |
| 60 | 0.44 | 0.66 | 1.26% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.33 | 0.33 | 0.34 | 0.37 | 0.37 | 0.35 | 0.35 | 0.33 | 0.33 | 0.33 | 0.34 | 0.34 | 0.37 | 0.35 | 0.36 | 0.35 | 0.33 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.20 | -0.05 | 0.04 | -0.74 | 0.20 | -0.05 |
| 2013 | 0.74 | 1.83 | 1.50 | 2.58 | 1.65 | 1.83 | 1.50 |
| 2014 | 0.39 | 1.81 | 1.41 | 1.90 | 0.88 | 1.81 | 1.41 |
| 2015 | 0.37 | 1.67 | 1.35 | 2.47 | 1.51 | 1.67 | 1.35 |
| 2016 | -0.07 | -0.80 | -1.15 | -1.00 | -1.95 | -0.80 | -1.15 |
| 2017 | 0.02 | 1.46 | 1.04 | 0.66 | -0.34 | 1.46 | 1.04 |
| 2018 | 0.14 | 0.91 | 0.65 | -0.11 | -0.81 | 0.91 | 0.65 |
| 2019 | 0.28 | -0.51 | -0.74 | -0.16 | -0.83 | -0.51 | -0.74 |
| 2020 | 0.52 | 0.22 | 0.09 | -0.18 | -0.56 | 0.22 | 0.09 |
| 2021 | 1.00 | 1.72 | 1.54 | 1.16 | 0.66 | 1.72 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -52% of the gross P&L (14% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.84% against 1.90%).
- Against the market: long side 1.16% a year (Sharpe 0.63), short side 0.71% (Sharpe 0.49; positive = its names lagged the market); long share 62%. Raw: long 9.03%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.51% | 0.73 | 0.21 |
| mid | 31% | 0.59% | 0.53 | 0.33 |
| high | 42% | 0.80% | 0.41 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.066% | 3.5% | 40 |
| SOLR@2008-07-24 |  | 0.061% | 3.2% | 506 |
| NVAX@2004-01-02 | NVAX | 0.052% | 2.8% | 985 |
| AMD@2004-01-02 | AMD | 0.049% | 2.6% | 1532 |
| FB@2012-05-18 | FB | 0.045% | 2.4% | 2162 |
| ESPR@2013-06-26 | ESPR | 0.044% | 2.3% | 1762 |
| TNDM@2013-11-14 | TNDM | 0.040% | 2.1% | 903 |
| AVII@2004-01-02 | SRPT | -0.037% | -2.0% | 2328 |
| NAV@2004-01-02 |  | 0.036% | 1.9% | 2411 |
| OCN@2004-01-02 | OCN | 0.035% | 1.8% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00456 | 140.1% | 0.6395% | 3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00162 | 171.6% | -0.2774% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2551% | 1.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00320 | 71.9% | -0.2304% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00232 | -92.8% | 0.2151% | 1.1% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2017% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00184 | 97.6% | -0.1797% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00186 | 85.8% | -0.1596% | -0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00144 | 98.0% | 0.1409% | 0.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00255 | -55.0% | 0.1404% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: -35% of the gross P&L (11% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.22% against 1.23%).
- Against the market: long side 1.06% a year (Sharpe 0.68), short side 0.16% (Sharpe 0.11; positive = its names lagged the market); long share 87%. Raw: long 8.94%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.31% | 0.46 | 0.18 |
| mid | 28% | 0.34% | 0.34 | 0.32 |
| high | 47% | 0.58% | 0.35 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.064% | 5.2% | 442 |
| WLL@2004-01-02 | WLL | 0.056% | 4.6% | 1992 |
| NFLX@2004-01-02 | NFLX | 0.053% | 4.3% | 2505 |
| FSLR@2006-11-17 | FSLR | 0.050% | 4.1% | 2291 |
| AVII@2004-01-02 | SRPT | -0.050% | -4.1% | 2202 |
| RIMM@2004-01-02 | BB | 0.045% | 3.7% | 2035 |
| AMD@2004-01-02 | AMD | 0.042% | 3.4% | 1525 |
| APA@2004-01-02 | APA | -0.041% | -3.3% | 2324 |
| INHX@2004-06-04 |  | 0.040% | 3.2% | 40 |
| RH@2012-11-02 | RH | 0.037% | 3.0% | 1816 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00277 | 140.1% | 0.3881% | 3.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00323 | -92.8% | 0.3000% | 2.4% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00194 | 114.4% | -0.2216% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1873% | -1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00172 | 97.6% | -0.1679% | -1.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00296 | -55.0% | 0.1629% | 1.3% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00304 | 52.5% | -0.1598% | -1.3% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.00303 | -50.7% | -0.1534% | -1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00141 | 108.3% | -0.1523% | -1.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00291 | -51.9% | 0.1509% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.30 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **92,577**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
