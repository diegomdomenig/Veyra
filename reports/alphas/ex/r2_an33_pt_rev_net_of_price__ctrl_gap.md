# r2_an33_pt_rev_net_of_price__ctrl_gap

Control: gapP alone on the main's items (the price move since the broker's previous target: the stale part of the revision).

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 26% / 43% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / 0.45% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.03 | -0.04 |
| residual Sharpe after momentum and reversal | 0.39 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.35 |
| rank IC x 100 | 0.18 | 0.25 |
| IC t-stat | 2.39 | 2.63 |
| P&L t-stat, gross, unsmoothed | 0.11 | -0.15 |
| Sharpe, gross, best-net half-life | 0.50 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.39** | 0.88 | -0.05 | 0.68 |
| unsmoothed (h0) | 0.03 | -0.10 | 0.71 | -0.20 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.13 | 0.03 | -0.06 | -0.02 | 0.79 | 0.03 | 0.35 | 0.17 | -0.32 | -0.35 | -0.27 | -0.25 | 0.22 | 0.68 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.03 | -1.70% | 1.65% | 13.1% |
| 2 | -0.26 | 0.00 | -1.39% | 1.15% | 9.1% |
| 5 | -0.21 | 0.01 | -1.09% | 0.93% | 7.3% |
| 10 | -0.15 | 0.04 | -0.78% | 0.76% | 6.1% |
| 20 | 0.01 | 0.17 | 0.04% | 0.62% | 4.9% |
| 40 | 0.31 | 0.46 | 1.50% | 0.49% | 3.9% |
| 60 | 0.36 | 0.50 | 1.71% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.17 | 0.17 | 0.18 | 0.19 | 0.19 | 0.20 | 0.19 | 0.21 | 0.22 | 0.23 | 0.24 | 0.22 | 0.19 | 0.21 | 0.21 | 0.22 | 0.23 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.74 | 0.57 | 0.20 | -0.23 | 0.74 | 0.57 |
| 2013 | 0.29 | 1.62 | 1.41 | 1.55 | 1.07 | 1.62 | 1.41 |
| 2014 | 0.09 | 0.56 | 0.36 | 0.18 | -0.20 | 0.56 | 0.36 |
| 2015 | 0.22 | 1.83 | 1.70 | 0.25 | -0.05 | 1.83 | 1.70 |
| 2016 | -0.17 | -0.63 | -0.79 | -0.12 | -0.44 | -0.63 | -0.79 |
| 2017 | -0.23 | 0.53 | 0.39 | -0.59 | -0.86 | 0.53 | 0.39 |
| 2018 | 0.37 | 0.05 | -0.09 | -0.03 | -0.41 | 0.05 | -0.09 |
| 2019 | 0.02 | -1.12 | -1.26 | -0.30 | -0.67 | -1.12 | -1.26 |
| 2020 | 0.37 | 0.85 | 0.74 | -0.25 | -0.55 | 0.85 | 0.74 |
| 2021 | 0.59 | 1.08 | 0.92 | 0.28 | -0.14 | 1.08 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -13% of the gross P&L (26% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 2.27% against 2.41%).
- Against the market: long side 2.00% a year (Sharpe 0.55), short side 0.45% (Sharpe 0.15; positive = its names lagged the market); long share 82%. Raw: long 9.83%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.03% | 0.02 | 0.18 |
| mid | 50% | 1.20% | 0.53 | 0.32 |
| high | 49% | 1.18% | 0.41 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.216% | 9.0% | 1532 |
| INHX@2004-06-04 |  | 0.206% | 8.6% | 40 |
| AVII@2004-01-02 | SRPT | 0.194% | 8.1% | 2318 |
| SHOP@2015-05-21 | SHOP | 0.162% | 6.7% | 1324 |
| NVDA@2004-01-02 | NVDA | 0.159% | 6.6% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.149% | -6.2% | 2053 |
| AEGR@2010-10-22 | AEGR | 0.124% | 5.2% | 817 |
| TROX@2012-06-18 | TROX | 0.111% | 4.6% | 411 |
| VSI@2009-10-28 | VSI | 0.107% | 4.4% | 1469 |
| NKTR@2004-01-02 | NKTR | -0.102% | -4.2% | 2226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01435 | 140.1% | 2.0105% | 8.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.01155 | 145.0% | 1.6739% | 7.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.02377 | -55.7% | -1.3242% | -5.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.02326 | 52.5% | 1.2215% | 5.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01206 | 87.7% | -1.0584% | -4.4% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.02313 | 37.0% | 0.8553% | 3.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00614 | 120.1% | -0.7378% | -3.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00925 | 73.9% | 0.6828% | 2.8% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.01616 | -41.8% | -0.6758% | -2.8% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.01060 | 59.0% | 0.6248% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -817% of the gross P&L (22% of the absolute contributions); top 10 names: 341%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.23% against 0.18%).
- Against the market: long side 1.00% a year (Sharpe 0.27), short side -0.78% (Sharpe -0.19; positive = its names lagged the market); long share 469%. Raw: long 8.65%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | -0.14% | -0.06 | 0.15 |
| mid | -141% | -0.26% | -0.09 | 0.30 |
| high | 318% | 0.58% | 0.16 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.304% | 166.3% | 806 |
| FSLR@2006-11-17 | FSLR | 0.279% | 152.6% | 1104 |
| TROX@2012-06-18 | TROX | 0.239% | 131.0% | 135 |
| ATW@2004-01-02 | ATW | -0.218% | -119.3% | 402 |
| WLL@2004-01-02 | WLL | 0.203% | 111.2% | 738 |
| PCRX@2011-02-03 | PCRX | 0.198% | 108.5% | 708 |
| SOLR@2008-07-24 |  | -0.192% | -105.2% | 155 |
| MW@2004-01-02 | TLRD | -0.179% | -98.0% | 142 |
| FOSL@2004-01-02 | FOSL | -0.175% | -95.7% | 316 |
| NVDA@2004-01-02 | NVDA | 0.165% | 90.1% | 1430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.16185 | 12.5% | -2.0301% | -111.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02432 | 73.9% | 1.7962% | 98.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01668 | 97.6% | -1.6289% | -89.3% |  |
| 2017-09-29 | ZYNE@2015-08-05 | ZYNE | -0.13931 | -11.4% | 1.5938% | 87.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00932 | 140.1% | 1.3063% | 71.6% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | -0.07141 | 16.2% | -1.1566% | -63.4% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | 0.02789 | 40.6% | 1.1333% | 62.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00966 | 114.4% | -1.1051% | -60.6% |  |
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.03406 | -32.2% | -1.0976% | -60.2% |  |
| 2017-11-02 | FNSR@2004-01-02 | FNSR | -0.07091 | -14.2% | 1.0079% | 55.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.23 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **91,737**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
