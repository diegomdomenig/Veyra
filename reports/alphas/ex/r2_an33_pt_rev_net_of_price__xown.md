# r2_an33_pt_rev_net_of_price__xown

As main with the stock's own 42-session log return through t-1 regressed out per session.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.78 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.81 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 30% / 86% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.63% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 1.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.95 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.69 | 0.80 |
| residual Sharpe after momentum and reversal | 0.78 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 1.01 |
| rank IC x 100 | 0.06 | 0.11 |
| IC t-stat | 1.20 | 2.11 |
| P&L t-stat, gross, unsmoothed | 2.13 | 2.58 |
| Sharpe, gross, best-net half-life | 0.76 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.73 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.76 | **0.78** | -0.05 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.72 | -0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.03 | 0.01 | 0.02 | -0.01 | -0.07 | -0.03 | -0.05 | -0.07 | -0.02 | 0.07 | 0.02 | 0.04 | 0.00 | 0.02 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.69 | 0.83% | 1.82% | 14.5% |
| 2 | 0.26 | 0.62 | 1.05% | 1.21% | 9.6% |
| 5 | 0.32 | 0.64 | 1.23% | 0.97% | 7.7% |
| 10 | 0.40 | 0.70 | 1.43% | 0.80% | 6.3% |
| 20 | 0.49 | 0.76 | 1.63% | 0.64% | 5.1% |
| 40 | 0.40 | 0.67 | 1.14% | 0.51% | 4.1% |
| 60 | 0.35 | 0.61 | 0.93% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.09 | 0.09 | 0.06 | 0.07 | 0.06 | 0.07 | 0.08 | 0.07 | 0.06 | 0.07 | 0.03 | 0.04 | 0.04 | 0.06 | 0.04 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.36 | 0.05 | 0.57 | 0.02 | 0.36 | 0.05 |
| 2013 | 0.17 | -0.75 | -1.23 | -0.11 | -1.02 | -0.75 | -1.23 |
| 2014 | 0.09 | 0.97 | 0.71 | 1.85 | 1.37 | 0.97 | 0.71 |
| 2015 | 0.15 | 0.23 | -0.06 | 1.33 | 0.85 | 0.23 | -0.06 |
| 2016 | -0.07 | -0.47 | -0.71 | -0.03 | -0.43 | -0.47 | -0.71 |
| 2017 | 0.09 | 2.20 | 2.02 | 0.61 | 0.32 | 2.20 | 2.02 |
| 2018 | 0.02 | 2.81 | 2.60 | 0.62 | 0.08 | 2.81 | 2.60 |
| 2019 | 0.14 | -0.37 | -0.73 | 0.41 | -0.28 | -0.37 | -0.73 |
| 2020 | -0.05 | -0.49 | -0.92 | 1.53 | 0.73 | -0.49 | -0.92 |
| 2021 | -0.03 | 0.58 | 0.19 | 0.48 | -0.27 | 0.58 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.76

- Top 1% of name-days: 87% of the gross P&L (30% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.50% against 2.52%).
- Against the market: long side 1.11% a year (Sharpe 0.35), short side 1.39% (Sharpe 0.43; positive = its names lagged the market); long share 44%. Raw: long 8.75%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.29% | 0.63 | 0.17 |
| mid | 18% | 0.46% | 0.20 | 0.32 |
| high | 31% | 0.77% | 0.35 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.414% | 16.4% | 2178 |
| FOSL@2004-01-02 | FOSL | 0.378% | 15.0% | 2008 |
| SOLR@2008-07-24 |  | 0.333% | 13.2% | 472 |
| TGTX@2013-05-30 | TGTX | 0.266% | 10.5% | 1032 |
| BAS@2005-12-09 | BAS | 0.215% | 8.5% | 1004 |
| NCMI@2007-02-08 | NCMI | 0.209% | 8.3% | 1235 |
| CWEI@2004-01-02 |  | 0.192% | 7.6% | 1340 |
| AVII@2004-01-02 | SRPT | -0.182% | -7.2% | 2190 |
| BLUE@2013-06-19 | BLUE | 0.173% | 6.9% | 1649 |
| ZYNE@2015-08-05 | ZYNE | 0.168% | 6.7% | 409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.02110 | 87.7% | 1.8507% | 7.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01793 | -92.8% | 1.6635% | 6.6% | yes |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.21491 | 7.4% | -1.5952% | -6.3% |  |
| 2017-11-08 | PCRX@2011-02-03 | PCRX | 0.08219 | 17.0% | 1.3953% | 5.5% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.03991 | -26.1% | 1.0402% | 4.1% |  |
| 2017-11-02 | ALNY@2004-05-28 | ALNY | 0.10071 | 10.3% | 1.0397% | 4.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01398 | 73.9% | -1.0324% | -4.1% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.01666 | -61.6% | 1.0268% | 4.1% |  |
| 2017-11-03 | PCRX@2011-02-03 | PCRX | 0.10562 | 9.2% | 0.9747% | 3.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01677 | -55.0% | 0.9223% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 87% of the gross P&L (23% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.79% against 2.90%).
- Against the market: long side 1.84% a year (Sharpe 0.50), short side 1.04% (Sharpe 0.27; positive = its names lagged the market); long share 64%. Raw: long 9.52%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.28% | 0.13 | 0.15 |
| mid | 21% | 0.61% | 0.20 | 0.30 |
| high | 69% | 2.01% | 0.73 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.453% | -15.7% | 222 |
| NKTR@2004-01-02 | NKTR | 0.406% | 14.0% | 687 |
| SOLR@2008-07-24 |  | 0.288% | 10.0% | 155 |
| NCMI@2007-02-08 | NCMI | 0.273% | 9.4% | 305 |
| BKHM@2004-09-20 | OCLR | -0.264% | -9.1% | 42 |
| FOSL@2004-01-02 | FOSL | 0.222% | 7.7% | 316 |
| ATW@2004-01-02 | ATW | -0.219% | -7.6% | 402 |
| ACOR@2006-02-10 | ACOR | -0.207% | -7.2% | 151 |
| ZONA@2004-01-02 | RPRX | 0.203% | 7.0% | 104 |
| CLVS@2011-11-16 | CLVS | 0.185% | 6.4% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.12850 | -25.7% | -3.3007% | -11.4% |  |
| 2017-06-13 | OMER@2009-10-08 | OMER | -0.13033 | 14.5% | -1.8901% | -6.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01917 | -92.8% | 1.7784% | 6.1% | yes |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.06450 | -26.1% | 1.6812% | 5.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.02883 | 55.4% | -1.5963% | -5.5% |  |
| 2017-06-14 | OMER@2009-10-08 | OMER | -0.13058 | 12.2% | -1.5939% | -5.5% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.09617 | 16.2% | 1.5578% | 5.4% |  |
| 2017-06-12 | OMER@2009-10-08 | OMER | -0.12550 | 11.8% | -1.4856% | -5.1% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.02944 | 44.9% | 1.3214% | 4.6% |  |
| 2017-06-27 | OMER@2009-10-08 | OMER | -0.14076 | -9.4% | 1.3173% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.07 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **91,821**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
