# r2_fl18_accountability_cluster__narrow

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; warnings narrowed to 4.02 and NT filings; half-life 63 sessions, cut at 252.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -455% / 36% / -97% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.62 |
| IC t-stat (Newey-West, 10 lags) | -2.09 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0108 / -2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.14 |
| residual Sharpe after momentum and reversal | 0.30 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.23 |
| rank IC x 100 | -0.40 | 0.14 |
| IC t-stat | -2.09 | 1.12 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.41 |
| Sharpe, gross, best-net half-life | 0.31 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.30** | 0.09 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.26 | 0.22 | 0.10 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.11 | 0.11 | -0.03 | -0.11 | 0.10 | 0.07 | 0.07 | 0.06 | -0.09 | -0.09 | -0.02 | -0.07 | 0.00 | 0.06 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.26 | 0.14% | 0.46% | 3.7% |
| 2 | 0.05 | 0.25 | 0.17% | 0.39% | 3.1% |
| 5 | 0.05 | 0.24 | 0.17% | 0.37% | 2.9% |
| 10 | 0.06 | 0.25 | 0.19% | 0.36% | 2.8% |
| 20 | 0.07 | 0.26 | 0.23% | 0.35% | 2.7% |
| 40 | 0.09 | 0.28 | 0.29% | 0.33% | 2.6% |
| 60 | 0.12 | 0.31 | 0.36% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.41 | -0.39 | -0.39 | -0.39 | -0.39 | -0.37 | -0.36 | -0.36 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.35 | -0.34 | -0.34 | -0.36 | -0.35 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.83 | -1.80 | -2.01 | -1.50 | -1.75 | -1.80 | -2.01 |
| 2013 | -0.48 | 1.78 | 1.56 | 1.59 | 1.33 | 1.78 | 1.56 |
| 2014 | -1.13 | 1.00 | 0.80 | 1.18 | 0.96 | 1.00 | 0.80 |
| 2015 | -0.56 | -0.18 | -0.39 | -0.15 | -0.39 | -0.18 | -0.39 |
| 2016 | 0.16 | -0.16 | -0.41 | -1.44 | -1.69 | -0.16 | -0.41 |
| 2017 | -0.34 | 0.88 | 0.69 | 1.23 | 1.02 | 0.88 | 0.69 |
| 2018 | 0.41 | 2.18 | 1.98 | 2.16 | 1.94 | 2.18 | 1.98 |
| 2019 | 0.23 | -1.50 | -1.71 | -1.30 | -1.54 | -1.50 | -1.71 |
| 2020 | -0.14 | 0.07 | -0.11 | 0.09 | -0.11 | 0.07 | -0.11 |
| 2021 | -1.33 | 0.81 | 0.66 | 0.48 | 0.31 | 0.81 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -455% of the gross P&L (36% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.84% against 0.94%).
- Against the market: long side 0.33% a year (Sharpe 0.20), short side 0.57% (Sharpe 0.16; positive = its names lagged the market); long share 37%. Raw: long 8.20%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.09% | 0.05 | 0.44 |
| mid | -25% | -0.24% | -0.13 | 0.33 |
| high | 115% | 1.09% | 0.68 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.201% | -21.4% | 691 |
| BE@2018-07-25 | BE | -0.178% | -18.9% | 547 |
| SOLR@2008-07-24 |  | 0.175% | 18.6% | 506 |
| APPY@2007-08-28 | RIOT | -0.160% | -17.0% | 439 |
| CWEI@2004-01-02 |  | -0.146% | -15.5% | 1340 |
| CAKE@2004-01-02 | CAKE | -0.141% | -15.0% | 2517 |
| DK@2006-05-04 | DK | -0.141% | -15.0% | 2517 |
| MJES@2005-01-26 | PTE | 0.139% | 14.7% | 272 |
| HIBB@2004-01-02 | HIBB | -0.136% | -14.5% | 2517 |
| UCTT@2004-03-25 | UCTT | -0.127% | -13.5% | 1196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00845 | 170.8% | -1.4427% | -15.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01116 | 85.8% | -0.9579% | -10.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00854 | -92.8% | 0.7919% | 8.4% | yes |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | -0.01337 | 58.6% | -0.7837% | -8.3% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.01209 | 52.3% | -0.6321% | -6.7% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | -0.01484 | 40.2% | -0.5974% | -6.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01148 | -48.0% | 0.5513% | 5.9% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01092 | -49.9% | 0.5451% | 5.8% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.00998 | -49.6% | 0.4953% | 5.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00763 | 64.9% | -0.4952% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -579% of the gross P&L (40% of the absolute contributions); top 10 names: -119%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.79% against 0.85%).
- Against the market: long side 0.14% a year (Sharpe 0.08), short side 0.65% (Sharpe 0.17; positive = its names lagged the market); long share 18%. Raw: long 8.01%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.44 |
| mid | 11% | 0.09% | 0.05 | 0.33 |
| high | 89% | 0.75% | 0.42 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.328% | -38.6% | 547 |
| CWEI@2004-01-02 |  | -0.283% | -33.4% | 1340 |
| APPY@2007-08-28 | RIOT | -0.214% | -25.3% | 439 |
| SOLR@2008-07-24 |  | 0.212% | 24.9% | 506 |
| NVAX@2004-01-02 | NVAX | -0.205% | -24.1% | 985 |
| TEN@2004-01-02 | TEN | 0.204% | 24.1% | 2181 |
| TSLA@2010-06-29 | TSLA | -0.204% | -24.0% | 2517 |
| DY@2004-01-02 | DY | -0.179% | -21.1% | 2517 |
| ITMN@2004-01-02 |  | -0.175% | -20.6% | 691 |
| PUMP@2017-03-17 | PUMP | 0.158% | 18.6% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00848 | 170.8% | -1.4482% | -17.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01699 | 64.9% | -1.1023% | -13.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01052 | -92.8% | 0.9759% | 11.5% | yes |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | -0.01393 | 58.6% | -0.8161% | -9.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.01022 | 76.2% | -0.7786% | -9.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00906 | 85.8% | -0.7779% | -9.2% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01566 | 45.2% | -0.7080% | -8.4% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.01093 | -64.1% | 0.7002% | 8.3% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01381 | -48.0% | 0.6630% | 7.8% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | -0.01238 | 52.3% | -0.6471% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.33 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **13,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
