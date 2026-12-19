# r2_an35_pt_breadth__w10

As main over the last 10 sessions (short hold).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 18% / 45% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | 0.0080 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.29 |
| residual Sharpe after momentum and reversal | 0.27 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.39 |
| rank IC x 100 | 0.11 | 0.20 |
| IC t-stat | 1.63 | 2.53 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.89 |
| Sharpe, gross, best-net half-life | 0.44 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.27** | 0.67 | -0.02 | 0.76 |
| unsmoothed (h0) | 0.18 | 0.17 | 0.38 | -0.18 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.14 | 0.06 | -0.04 | -0.06 | 0.81 | 0.00 | 0.34 | 0.22 | -0.37 | -0.33 | -0.30 | -0.26 | 0.27 | 0.75 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.18 | -3.90% | 4.27% | 33.9% |
| 2 | -0.81 | 0.10 | -2.61% | 2.69% | 21.3% |
| 5 | -0.57 | 0.12 | -1.76% | 1.88% | 14.9% |
| 10 | -0.28 | 0.22 | -0.85% | 1.29% | 10.2% |
| 20 | -0.01 | 0.34 | -0.04% | 0.85% | 6.8% |
| 40 | 0.16 | 0.41 | 0.54% | 0.60% | 4.8% |
| 60 | 0.22 | 0.44 | 0.79% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.09 | 0.11 | 0.10 | 0.11 | 0.07 | 0.10 | 0.11 | 0.16 | 0.13 | 0.10 | 0.07 | 0.07 | 0.11 | 0.09 | 0.11 | 0.09 | 0.05 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | -0.45 | -0.71 | -0.59 | -2.42 | -0.45 | -0.71 |
| 2013 | 0.42 | 1.41 | 1.09 | 1.97 | 0.03 | 1.41 | 1.09 |
| 2014 | 0.05 | 1.68 | 1.31 | 1.47 | -0.29 | 1.68 | 1.31 |
| 2015 | -0.22 | 0.97 | 0.72 | 1.13 | -0.28 | 0.97 | 0.72 |
| 2016 | 0.10 | -0.82 | -1.12 | -1.17 | -2.48 | -0.82 | -1.12 |
| 2017 | -0.03 | 1.21 | 0.94 | 1.18 | 0.08 | 1.21 | 0.94 |
| 2018 | 0.07 | 0.72 | 0.49 | -0.85 | -2.32 | 0.72 | 0.49 |
| 2019 | 0.10 | -0.72 | -0.93 | -0.59 | -2.02 | -0.72 | -0.93 |
| 2020 | 0.05 | 0.36 | 0.22 | -0.50 | -1.38 | 0.36 | 0.22 |
| 2021 | 0.34 | 1.08 | 0.89 | 0.24 | -1.04 | 1.08 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -76% of the gross P&L (18% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.52% against 1.55%).
- Against the market: long side 1.09% a year (Sharpe 0.45), short side 0.46% (Sharpe 0.25; positive = its names lagged the market); long share 70%. Raw: long 8.96%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.08% | 0.12 | 0.16 |
| mid | 31% | 0.49% | 0.39 | 0.30 |
| high | 63% | 0.98% | 0.37 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.103% | 6.6% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.091% | 5.9% | 2517 |
| SQ@2015-11-19 | SQ | 0.085% | 5.5% | 1279 |
| FB@2012-05-18 | FB | 0.067% | 4.3% | 2162 |
| CMG@2006-01-26 | CMG | 0.063% | 4.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.061% | 3.9% | 923 |
| AMD@2004-01-02 | AMD | 0.059% | 3.8% | 1528 |
| AMZN@2004-01-02 | AMZN | 0.058% | 3.7% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.055% | 3.6% | 1761 |
| SHOP@2015-05-21 | SHOP | 0.049% | 3.1% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01041 | -35.5% | 0.3697% | 2.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00451 | 71.9% | -0.3244% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00134 | 171.6% | -0.2308% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00158 | 145.0% | 0.2289% | 1.5% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00479 | 44.0% | -0.2108% | -1.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00271 | 74.6% | -0.2021% | -1.3% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.00934 | 21.4% | -0.2001% | -1.3% |  |
| 2017-11-01 | GRPN@2011-11-04 | GRPN | 0.02726 | 7.3% | 0.2000% | 1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00215 | -92.8% | 0.1998% | 1.3% | yes |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.00873 | 22.0% | 0.1922% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -51% of the gross P&L (16% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.64% against 0.62%).
- Against the market: long side 0.92% a year (Sharpe 0.35), short side -0.30% (Sharpe -0.11; positive = its names lagged the market); long share 148%. Raw: long 8.81%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.27% | 0.22 | 0.13 |
| mid | -17% | -0.10% | -0.06 | 0.28 |
| high | 74% | 0.46% | 0.17 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.161% | 25.9% | 891 |
| ESPR@2013-06-26 | ESPR | -0.161% | -25.8% | 540 |
| FRED@2004-01-02 | FRED | 0.147% | 23.5% | 180 |
| ZGNX@2010-11-23 | ZGNX | 0.125% | 20.1% | 253 |
| AAOI@2013-09-26 | AAOI | 0.125% | 20.1% | 281 |
| CMG@2006-01-26 | CMG | 0.124% | 19.9% | 1854 |
| NVDA@2004-01-02 | NVDA | 0.123% | 19.8% | 1563 |
| UARM@2005-11-18 | UA | 0.122% | 19.6% | 932 |
| FL@2004-01-02 | FL | 0.114% | 18.3% | 1164 |
| CELG@2004-01-02 | CELG | 0.113% | 18.1% | 991 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-18 | FL@2004-01-02 | FL | -0.04283 | -27.9% | 1.1959% | 19.2% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.10546 | 11.0% | 1.1584% | 18.6% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | -0.06900 | -16.4% | 1.1293% | 18.2% |  |
| 2017-10-26 | TREE@2008-08-21 | TREE | -0.06328 | 15.3% | -0.9701% | -15.6% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.01668 | -57.4% | 0.9569% | 15.4% |  |
| 2017-10-31 | UARM@2005-11-18 | UA | -0.04195 | -21.8% | 0.9137% | 14.7% |  |
| 2017-10-06 | AXON@2015-06-11 | AXON | -0.08002 | -11.0% | 0.8790% | 14.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00641 | 130.4% | -0.8364% | -13.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01085 | 73.9% | 0.8013% | 12.9% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.03766 | 20.8% | 0.7828% | 12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.20 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **92,437**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
