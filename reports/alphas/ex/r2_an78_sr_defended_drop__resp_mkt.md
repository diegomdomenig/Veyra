# r2_an78_sr_defended_drop__resp_mkt

As ctrl_resp, market + style neutralisation.

Family AN, catalogue idea AN78; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.92 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.87 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 211% / 22% / -3% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.73% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.70.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.50 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.59 | 0.38 |
| residual Sharpe after momentum and reversal | 0.92 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.50 |
| rank IC x 100 | 0.62 | -0.10 |
| IC t-stat | 2.83 | -1.45 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.28 |
| Sharpe, gross, best-net half-life | 0.78 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.30 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.80 | **0.92** | -0.11 | 0.04 | 0.09 |
| unsmoothed (h0) | 0.59 | 0.53 | -0.05 | 0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.34 | 0.01 | 0.02 | 0.03 | -0.40 | -0.03 | -0.05 | 0.02 | 0.17 | 0.15 | 0.28 | 0.19 | -0.13 | 0.30 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.59 | -0.02% | 1.41% | 11.2% |
| 2 | 0.17 | 0.69 | 0.43% | 1.09% | 8.7% |
| 5 | 0.25 | 0.74 | 0.60% | 0.91% | 7.2% |
| 10 | 0.36 | 0.80 | 0.80% | 0.73% | 5.8% |
| 20 | 0.40 | 0.78 | 0.86% | 0.56% | 4.4% |
| 40 | 0.30 | 0.62 | 0.65% | 0.44% | 3.5% |
| 60 | 0.27 | 0.56 | 0.59% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.68 | 0.68 | 0.66 | 0.64 | 0.66 | 0.69 | 0.63 | 0.69 | 0.66 | 0.61 | 0.62 | 0.66 | 0.64 | 0.57 | 0.62 | 0.69 | 0.65 | 0.73 | 0.71 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.09 | 0.97 | 0.47 | 0.19 | -0.49 | 0.85 | 0.40 |
| 2013 | 0.99 | -0.23 | -0.79 | -1.00 | -1.74 | -0.02 | -0.52 |
| 2014 | 0.67 | 1.03 | 0.57 | 1.66 | 1.08 | 1.04 | 0.64 |
| 2015 | 1.12 | -0.13 | -0.57 | -0.93 | -1.51 | 0.05 | -0.31 |
| 2016 | 0.19 | 1.27 | 0.81 | 0.69 | 0.00 | 1.41 | 1.03 |
| 2017 | 0.01 | -0.94 | -1.43 | -1.43 | -2.06 | -0.66 | -1.06 |
| 2018 | -0.50 | 2.22 | 1.70 | 3.44 | 2.68 | 1.81 | 1.38 |
| 2019 | -0.23 | 0.82 | 0.30 | 0.41 | -0.21 | 1.07 | 0.61 |
| 2020 | 1.60 | 0.70 | 0.36 | 0.67 | 0.22 | 0.91 | 0.63 |
| 2021 | 1.41 | 1.98 | 1.64 | 2.08 | 1.56 | 1.25 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.80

- Top 1% of name-days: 211% of the gross P&L (22% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.89% against 1.78%).
- Against the market: long side 1.07% a year (Sharpe 0.52), short side 0.70% (Sharpe 0.52; positive = its names lagged the market); long share 61%. Raw: long 8.65%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.20% | 0.17 | 0.25 |
| mid | 16% | 0.29% | 0.23 | 0.32 |
| high | 72% | 1.29% | 0.88 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | -0.110% | -6.2% | 506 |
| GME@2004-01-02 | GME | -0.083% | -4.7% | 2285 |
| KBH@2004-01-02 | KBH | 0.069% | 3.9% | 2507 |
| CREE@2004-01-02 | WOLF | 0.069% | 3.9% | 2507 |
| MWK@2019-06-12 | ATER | 0.066% | 3.7% | 169 |
| MRTX@2013-07-15 | MRTX | -0.064% | -3.6% | 1102 |
| VRX@2004-01-02 | BHC | -0.061% | -3.5% | 2507 |
| BCEI@2011-12-15 |  | 0.058% | 3.3% | 1580 |
| OIS@2004-01-02 | OIS | -0.058% | -3.2% | 2075 |
| PBYI@2012-10-19 | PBYI | 0.056% | 3.1% | 1941 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00256 | 295.4% | 0.7553% | 4.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00689 | -92.8% | -0.6393% | -3.6% | yes |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00658 | 58.5% | 0.3847% | 2.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00716 | 51.2% | 0.3667% | 2.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00694 | -51.9% | -0.3600% | -2.0% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00545 | -55.0% | -0.2996% | -1.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00376 | 78.6% | 0.2959% | 1.7% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.00790 | 35.7% | 0.2822% | 1.6% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | 0.00727 | -37.2% | -0.2703% | -1.5% |  |
| 2020-06-29 | ICPT@2012-10-11 | ICPT | 0.00667 | -39.7% | -0.2650% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 362% of the gross P&L (31% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.79% against 1.63%).
- Against the market: long side 1.07% a year (Sharpe 0.36), short side 0.56% (Sharpe 0.38; positive = its names lagged the market); long share 66%. Raw: long 8.59%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.05% | 0.04 | 0.24 |
| mid | 8% | 0.13% | 0.08 | 0.32 |
| high | 89% | 1.45% | 0.77 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| P@2011-06-15 |  | 0.126% | 7.7% | 1635 |
| MSTR@2004-01-02 | MSTR | 0.118% | 7.2% | 2485 |
| PCG@2004-01-02 | PCG | 0.113% | 6.9% | 2485 |
| ARCT@2017-11-16 | ARCT | 0.107% | 6.5% | 355 |
| VRX@2004-01-02 | BHC | -0.103% | -6.3% | 2485 |
| SOLR@2008-07-24 |  | -0.098% | -6.0% | 506 |
| ACIA@2016-05-13 |  | 0.092% | 5.6% | 955 |
| MRTX@2013-07-15 | MRTX | -0.082% | -5.0% | 1080 |
| TPH@2013-01-31 | TPH | 0.082% | 5.0% | 1836 |
| ORCL@2004-01-02 | ORCL | 0.080% | 4.9% | 2485 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | 0.02641 | 35.6% | 0.9415% | 5.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00930 | -92.8% | -0.8624% | -5.3% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00954 | 74.6% | 0.7116% | 4.4% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.01612 | 40.2% | 0.6480% | 4.0% |  |
| 2015-01-13 | OCN@2004-01-02 | OCN | 0.01679 | -36.2% | -0.6073% | -3.7% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.01888 | 31.5% | 0.5938% | 3.6% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01189 | -49.5% | -0.5882% | -3.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00776 | 71.9% | 0.5584% | 3.4% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.01214 | 45.6% | 0.5538% | 3.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00600 | 87.0% | 0.5223% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.72 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **94,243**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
