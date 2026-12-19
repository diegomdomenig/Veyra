# r2_fc35_inventory_surprise_10q__h3

The main at DECAY 3 (from FC31-FC34, as __h5); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.49 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.56 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 16% / 50% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0113 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 6.4% |
| cost-model cost a year | 3.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.67 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.31 | 0.46 |
| residual Sharpe after momentum and reversal | 0.49 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.65 |
| rank IC x 100 | 0.25 | 0.22 |
| IC t-stat | 2.64 | 2.50 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.43 |
| Sharpe, gross, best-net half-life | 0.58 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.58 | **0.49** | 0.09 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.31 | 0.28 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | 0.01 | 0.02 | 0.02 | -0.02 | 0.17 | -0.04 | 0.02 | 0.09 | -0.08 | -0.08 | -0.03 | -0.02 | 0.13 | 0.06 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.31 | -2.45% | 3.09% | 24.6% |
| 2 | -0.65 | 0.27 | -1.34% | 1.82% | 14.5% |
| 5 | -0.35 | 0.37 | -0.81% | 1.57% | 12.4% |
| 10 | -0.58 | 0.22 | -1.08% | 1.34% | 10.6% |
| 20 | 0.08 | 0.58 | 0.17% | 0.81% | 6.4% |
| 40 | -0.02 | 0.25 | -0.05% | 0.39% | 3.1% |
| 60 | -0.00 | 0.26 | -0.00% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.06 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.17 | 0.07 | 0.06 | 0.10 | -0.04 | 0.01 | 0.11 | 0.07 | 0.03 | -0.13 | -0.07 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.53 | 0.42 | 0.72 | 0.12 | 0.53 | 0.42 |
| 2013 | 0.13 | -0.22 | -1.01 | 0.15 | -1.67 | -0.22 | -1.01 |
| 2014 | 0.22 | 1.99 | 1.21 | 0.18 | -1.91 | 1.99 | 1.21 |
| 2015 | 0.35 | 0.56 | 0.13 | 0.99 | -1.04 | 0.56 | 0.13 |
| 2016 | -0.11 | 1.16 | 0.75 | -0.01 | -1.38 | 1.16 | 0.75 |
| 2017 | 0.76 | -0.66 | -1.10 | 1.07 | -0.59 | -0.66 | -1.10 |
| 2018 | 0.15 | 1.24 | 0.64 | 1.73 | 0.03 | 1.24 | 0.64 |
| 2019 | 0.50 | 0.50 | 0.02 | 0.69 | -0.81 | 0.50 | 0.02 |
| 2020 | -0.15 | -0.23 | -0.84 | -0.91 | -1.80 | -0.23 | -0.84 |
| 2021 | 0.31 | 1.11 | 0.46 | 0.13 | -1.21 | 1.11 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.58

- Top 1% of name-days: 31% of the gross P&L (16% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.14% against 1.20%).
- Against the market: long side 1.34% a year (Sharpe 0.63), short side -0.13% (Sharpe -0.06; positive = its names lagged the market); long share 111%. Raw: long 7.78%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.35% | 0.28 | 0.29 |
| mid | 68% | 0.82% | 0.63 | 0.28 |
| high | 3% | 0.03% | 0.02 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.134% | 11.2% | 1773 |
| TEX@2004-01-02 | TEX | 0.123% | 10.3% | 2052 |
| MTW@2004-01-02 | MTW | -0.108% | -9.0% | 1752 |
| AAOI@2013-09-26 | AAOI | 0.094% | 7.9% | 1209 |
| TSLA@2010-06-29 | TSLA | 0.091% | 7.6% | 1810 |
| SOLR@2008-07-24 | GTAT | 0.089% | 7.4% | 44 |
| IRBT@2005-11-09 | IRBT | 0.086% | 7.2% | 1681 |
| FSLR@2006-11-17 | FSLR | 0.085% | 7.1% | 1783 |
| SWKS@2004-01-02 | SWKS | -0.084% | -7.0% | 1481 |
| TROX@2012-06-18 | TROX | 0.084% | 7.0% | 1085 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-12 | FSLR@2006-11-17 | FSLR | -0.05036 | 21.2% | -1.0700% | -8.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00861 | -92.8% | 0.7985% | 6.7% | yes |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.02485 | 25.1% | 0.6247% | 5.2% |  |
| 2020-02-04 | CREE@2004-01-02 | CREE | 0.07111 | 7.9% | 0.5650% | 4.7% |  |
| 2012-06-29 | TXN@2004-01-02 | TXN | -0.07468 | 6.8% | -0.5059% | -4.2% |  |
| 2012-12-10 | GTI@2004-01-02 | GTI | -0.06092 | -8.2% | 0.4998% | 4.2% |  |
| 2012-06-22 | FSLR@2006-11-17 | FSLR | -0.05329 | 9.2% | -0.4912% | -4.1% |  |
| 2018-11-01 | TRN@2004-01-02 | TRN | -0.02403 | -20.4% | 0.4908% | 4.1% |  |
| 2012-12-11 | SPW@2004-01-02 | SPW | 0.05354 | -9.1% | -0.4898% | -4.1% |  |
| 2012-06-12 | STJ@2004-01-02 | STJ | 0.07903 | -6.0% | -0.4717% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -98% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.70% against 0.70%).
- Against the market: long side 0.98% a year (Sharpe 0.53), short side -0.27% (Sharpe -0.16; positive = its names lagged the market); long share 138%. Raw: long 1.72%, short -1.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.21% | 0.13 | 0.07 |
| mid | 5% | 0.04% | 0.03 | 0.07 |
| high | 65% | 0.46% | 0.37 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRAY@2004-01-02 | CRAY | 0.209% | 29.8% | 65 |
| VSAT@2004-01-02 | VSAT | -0.125% | -17.9% | 60 |
| FOE@2004-01-02 | FOE | -0.123% | -17.6% | 82 |
| AMCC@2004-01-02 | AMCC | -0.110% | -15.7% | 22 |
| PLXS@2004-01-02 | PLXS | 0.098% | 13.9% | 70 |
| BHI@2004-01-02 | BKR | 0.097% | 13.9% | 55 |
| GTI@2004-01-02 | GTI | 0.097% | 13.9% | 23 |
| ENTG@2004-01-02 | ENTG | -0.096% | -13.7% | 88 |
| SCSC@2004-01-02 | SCSC | 0.096% | 13.7% | 64 |
| CAT@2004-01-02 | CAT | -0.094% | -13.5% | 97 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-03 | AMCC@2004-01-02 | AMCC | -0.11215 | 9.7% | -1.0823% | -15.5% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | 0.04598 | 19.7% | 0.9037% | 12.9% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | 0.04772 | 16.7% | 0.7993% | 11.4% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.06076 | 11.8% | -0.7161% | -10.2% |  |
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.07263 | 9.3% | 0.6725% | 9.6% |  |
| 2021-11-26 | PLXS@2004-01-02 | PLXS | -0.12945 | -5.0% | 0.6537% | 9.3% |  |
| 2015-12-14 | MW@2004-01-02 | MW | 0.07074 | -9.0% | -0.6352% | -9.1% |  |
| 2016-02-24 | SPWRA@2008-09-30 | SPWR | -0.05916 | 10.5% | -0.6218% | -8.9% |  |
| 2021-02-12 | COHR@2004-01-02 | COHR | -0.04425 | 13.8% | -0.6085% | -8.7% |  |
| 2017-12-11 | FNSR@2004-01-02 | FNSR | -0.07108 | 8.4% | -0.5991% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.06 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **85,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
