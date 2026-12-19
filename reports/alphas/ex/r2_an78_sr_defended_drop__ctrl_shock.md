# r2_an78_sr_defended_drop__ctrl_shock

Control: every shock (z[d] <= -3) at +1, DECAY(1, d+3, 21), against every other universe name at 0 (short-term reversal after a large fall).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.25 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.46 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 419% / 18% / 8% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.25 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.25 |
| residual Sharpe after momentum and reversal | 0.25 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.26 |
| rank IC x 100 | 0.15 | -0.13 |
| IC t-stat | 1.14 | -1.04 |
| P&L t-stat, gross, unsmoothed | 1.20 | 0.79 |
| Sharpe, gross, best-net half-life | 0.31 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.38 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.40 | **0.25** | -0.08 | 0.16 | 0.12 |
| unsmoothed (h0) | 0.39 | 0.17 | -0.07 | 0.21 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.14 | -0.32 | -0.01 | 0.03 | -0.04 | -0.48 | -0.13 | -0.11 | -0.02 | 0.24 | 0.28 | 0.32 | 0.28 | -0.15 | 0.38 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.39 | -1.29% | 1.89% | 15.0% |
| 2 | -0.41 | 0.40 | -0.83% | 1.38% | 11.0% |
| 5 | -0.30 | 0.39 | -0.59% | 1.10% | 8.8% |
| 10 | -0.21 | 0.37 | -0.41% | 0.88% | 7.0% |
| 20 | -0.17 | 0.31 | -0.33% | 0.69% | 5.5% |
| 40 | -0.22 | 0.16 | -0.46% | 0.56% | 4.4% |
| 60 | -0.25 | 0.08 | -0.56% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.15 | 0.12 | 0.16 | 0.15 | 0.17 | 0.16 | 0.16 | 0.16 | 0.14 | 0.14 | 0.14 | 0.11 | 0.08 | 0.09 | 0.13 | 0.05 | 0.07 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.69 | 1.01 | -0.12 | 1.28 | -0.11 | 1.12 | 0.46 |
| 2013 | 0.00 | -1.07 | -2.27 | -1.43 | -2.96 | -0.98 | -1.68 |
| 2014 | 0.98 | 0.39 | -0.43 | -0.04 | -1.08 | 0.03 | -0.45 |
| 2015 | -0.10 | -0.42 | -1.39 | -0.68 | -1.93 | 0.14 | -0.35 |
| 2016 | -0.00 | 0.51 | -0.50 | 0.57 | -0.67 | 1.16 | 0.60 |
| 2017 | -0.05 | -0.71 | -1.86 | -0.73 | -2.16 | -0.32 | -0.97 |
| 2018 | -0.63 | 0.77 | -0.42 | 1.57 | 0.04 | 0.09 | -0.56 |
| 2019 | -0.20 | 0.32 | -0.62 | -0.06 | -1.22 | 1.06 | 0.40 |
| 2020 | 0.32 | 0.66 | 0.24 | 0.69 | 0.18 | 0.09 | -0.17 |
| 2021 | 0.45 | 1.85 | 1.05 | 2.04 | 1.10 | 0.94 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.40

- Top 1% of name-days: 419% of the gross P&L (18% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.90% against 0.80%).
- Against the market: long side 0.53% a year (Sharpe 0.27), short side 0.28% (Sharpe 0.28; positive = its names lagged the market); long share 65%. Raw: long 8.39%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.17% | 0.17 | 0.34 |
| mid | -12% | -0.10% | -0.09 | 0.33 |
| high | 90% | 0.73% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.050% | -6.2% | 506 |
| GME@2004-01-02 | GME | -0.049% | -6.0% | 2285 |
| MSTR@2004-01-02 | MSTR | 0.045% | 5.6% | 2517 |
| P@2011-06-15 |  | 0.045% | 5.6% | 1635 |
| DXCM@2005-04-14 | DXCM | -0.043% | -5.3% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.041% | 5.1% | 989 |
| PTCT@2013-06-20 | PTCT | 0.039% | 4.9% | 1826 |
| ACAD@2004-05-27 | ACAD | -0.037% | -4.6% | 2245 |
| HRTX@2014-01-23 | HRTX | 0.037% | 4.6% | 1616 |
| YELL@2004-01-02 | YRCW | 0.037% | 4.5% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00257 | 193.5% | 0.4966% | 6.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00439 | -92.8% | -0.4073% | -5.1% | yes |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00735 | 36.2% | 0.2664% | 3.3% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | 0.00590 | -39.7% | -0.2345% | -2.9% |  |
| 2012-04-25 | AH@2010-05-20 | AH | 0.00553 | -41.9% | -0.2314% | -2.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00176 | 124.5% | 0.2188% | 2.7% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00360 | -60.0% | -0.2158% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2147% | 2.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00254 | 83.4% | 0.2117% | 2.6% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00518 | 40.2% | 0.2084% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 431% of the gross P&L (20% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.92% against 0.85%).
- Against the market: long side 0.52% a year (Sharpe 0.24), short side 0.34% (Sharpe 0.32; positive = its names lagged the market); long share 60%. Raw: long 8.38%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.27% | 0.24 | 0.34 |
| mid | -11% | -0.09% | -0.08 | 0.33 |
| high | 80% | 0.67% | 0.67 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.053% | -6.2% | 506 |
| GME@2004-01-02 | GME | -0.049% | -5.8% | 2285 |
| P@2011-06-15 |  | 0.047% | 5.6% | 1635 |
| CLVS@2011-11-16 | CLVS | -0.045% | -5.3% | 1913 |
| WVE@2015-11-11 | WVE | -0.045% | -5.3% | 632 |
| TK@2004-01-02 | TK | -0.043% | -5.1% | 1742 |
| ZONA@2004-01-02 | RPRX | -0.043% | -5.1% | 674 |
| HTI@2004-11-01 | HALO | -0.042% | -5.0% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.039% | 4.7% | 2517 |
| GCO@2004-01-02 | GCO | 0.038% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00382 | -92.8% | -0.3546% | -4.2% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00170 | 193.5% | 0.3284% | 3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00307 | 96.0% | 0.2949% | 3.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00439 | -63.6% | -0.2791% | -3.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00314 | 83.4% | 0.2617% | 3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00346 | 74.6% | 0.2582% | 3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00206 | 121.7% | 0.2510% | 3.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00288 | 87.0% | 0.2505% | 3.0% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00401 | -62.2% | -0.2491% | -3.0% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00404 | -60.0% | -0.2424% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.01 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **94,117**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
