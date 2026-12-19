# r2_an32_pt_rev_own_prev__muted

As main on revisions the tape has not confirmed by 15:30 of their known session k (sign(dT) * z1530[k] < 0.66, AN1's cut).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -20% / 29% / 47% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0054 / 2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.98% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.28 |
| residual Sharpe after momentum and reversal | 0.35 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.40 |
| rank IC x 100 | 0.16 | 0.14 |
| IC t-stat | 2.44 | 1.68 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.92 |
| Sharpe, gross, best-net half-life | 0.50 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.35** | 0.81 | -0.03 | 0.62 |
| unsmoothed (h0) | 0.28 | 0.15 | 0.73 | -0.12 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.14 | 0.01 | -0.06 | -0.01 | 0.75 | 0.01 | 0.32 | 0.15 | -0.32 | -0.32 | -0.25 | -0.23 | 0.22 | 0.61 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.28 | -0.42% | 1.76% | 14.0% |
| 2 | -0.08 | 0.18 | -0.46% | 1.22% | 9.7% |
| 5 | -0.04 | 0.18 | -0.24% | 0.99% | 7.8% |
| 10 | 0.10 | 0.30 | 0.54% | 0.81% | 6.4% |
| 20 | 0.23 | 0.41 | 1.17% | 0.64% | 5.0% |
| 40 | 0.32 | 0.48 | 1.51% | 0.51% | 4.1% |
| 60 | 0.34 | 0.50 | 1.60% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.11 | 0.10 | 0.11 | 0.12 | 0.11 | 0.12 | 0.13 | 0.10 | 0.11 | 0.11 | 0.09 | 0.10 | 0.08 | 0.06 | 0.08 | 0.07 | 0.08 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.73 | 0.56 | 1.03 | 0.52 | 0.73 | 0.56 |
| 2013 | 0.34 | 1.49 | 1.28 | 1.49 | 1.02 | 1.49 | 1.28 |
| 2014 | 0.05 | 0.21 | 0.00 | -1.13 | -1.51 | 0.21 | 0.00 |
| 2015 | 0.10 | 1.33 | 1.19 | 1.63 | 1.34 | 1.33 | 1.19 |
| 2016 | -0.10 | -1.25 | -1.43 | -0.13 | -0.49 | -1.25 | -1.43 |
| 2017 | 0.01 | 1.37 | 1.22 | -1.02 | -1.38 | 1.37 | 1.22 |
| 2018 | 0.25 | 0.81 | 0.65 | 1.48 | 1.16 | 0.81 | 0.65 |
| 2019 | 0.04 | -1.15 | -1.30 | -0.91 | -1.27 | -1.15 | -1.30 |
| 2020 | 0.35 | 0.61 | 0.49 | 0.18 | -0.13 | 0.61 | 0.49 |
| 2021 | 0.43 | 1.05 | 0.88 | 0.64 | 0.20 | 1.05 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -20% of the gross P&L (29% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.31% against 2.31%).
- Against the market: long side 1.37% a year (Sharpe 0.38), short side 0.98% (Sharpe 0.31; positive = its names lagged the market); long share 58%. Raw: long 9.21%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.67% | 0.39 | 0.16 |
| mid | 58% | 1.35% | 0.56 | 0.32 |
| high | 13% | 0.29% | 0.10 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.237% | 10.3% | 40 |
| AAVL@2014-07-31 | ADVM | 0.198% | 8.5% | 391 |
| AMD@2004-01-02 | AMD | 0.183% | 7.9% | 1532 |
| VSI@2009-10-28 | VSI | 0.170% | 7.3% | 1469 |
| TROX@2012-06-18 | TROX | 0.156% | 6.7% | 81 |
| ARWR@2004-09-03 | ARWR | 0.144% | 6.2% | 1245 |
| SNAP@2017-03-02 | SNAP | 0.141% | 6.1% | 967 |
| JUNO@2014-12-19 |  | -0.139% | -6.0% | 564 |
| TWTR@2013-11-07 | TWTR | -0.136% | -5.9% | 1803 |
| PBYI@2012-10-19 | PBYI | 0.134% | 5.8% | 978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01674 | 140.1% | 2.3453% | 10.1% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.04822 | -27.6% | 1.3318% | 5.8% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.02236 | -55.7% | -1.2455% | -5.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02097 | 52.5% | 1.1008% | 4.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00857 | 120.1% | -1.0286% | -4.5% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.02564 | 37.0% | 0.9484% | 4.1% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.01110 | 78.6% | -0.8732% | -3.8% |  |
| 2018-05-02 | SNAP@2017-03-02 | SNAP | -0.03495 | -21.9% | 0.7667% | 3.3% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.02004 | -36.5% | 0.7305% | 3.2% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.01156 | -60.6% | 0.7005% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -26% of the gross P&L (24% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.39% against 1.59%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 1.66% (Sharpe 0.39; positive = its names lagged the market); long share -2%. Raw: long 7.53%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.27% | 0.13 | 0.12 |
| mid | 32% | 0.50% | 0.16 | 0.28 |
| high | 52% | 0.82% | 0.20 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATW@2004-01-02 | ATW | -0.622% | -39.2% | 371 |
| TROX@2012-06-18 | TROX | 0.416% | 26.2% | 39 |
| SOLR@2008-07-24 |  | -0.369% | -23.2% | 141 |
| ACOR@2006-02-10 | ACOR | -0.355% | -22.4% | 130 |
| AVII@2004-01-02 | SRPT | -0.351% | -22.1% | 866 |
| PTCT@2013-06-20 | PTCT | 0.318% | 20.1% | 370 |
| VRX@2004-01-02 | BHC | 0.308% | 19.4% | 856 |
| CHK@2004-01-02 | CHK | 0.225% | 14.2% | 475 |
| AAPL@2004-01-02 | AAPL | 0.209% | 13.2% | 2218 |
| AMD@2004-01-02 | AMD | 0.200% | 12.6% | 889 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.03429 | -60.6% | 2.0770% | 13.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01197 | 140.1% | 1.6774% | 10.6% |  |
| 2017-03-31 | ACOR@2006-02-10 | ACOR | 0.07029 | -21.5% | -1.5109% | -9.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.02631 | -51.9% | -1.3642% | -8.6% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.03917 | -32.2% | -1.2620% | -8.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01684 | 74.6% | -1.2560% | -7.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.02222 | -55.0% | -1.2221% | -7.7% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.04421 | -27.6% | 1.2211% | 7.7% |  |
| 2018-01-30 | AKAO@2014-03-12 | AKAO | -0.11529 | 10.0% | -1.1571% | -7.3% |  |
| 2016-11-30 | ATW@2004-01-02 | ATW | -0.05482 | 21.0% | -1.1497% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.19 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **91,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
