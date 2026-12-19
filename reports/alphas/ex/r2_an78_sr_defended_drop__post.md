# r2_an78_sr_defended_drop__post

As main on responses only: items published before the open of d (the news that may have caused the fall) left out.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.75 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.79 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / -0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -175% / 25% / 122% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.75 | -0.42 |
| residual Sharpe after momentum and reversal | -0.06 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.03 |
| rank IC x 100 | 0.00 | 0.01 |
| IC t-stat | 0.06 | 0.13 |
| P&L t-stat, gross, unsmoothed | -2.85 | -1.47 |
| Sharpe, gross, best-net half-life | 0.11 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.06** | 0.31 | -0.03 | 0.26 |
| unsmoothed (h0) | -0.75 | -0.79 | 0.23 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.18 | -0.01 | 0.02 | 0.02 | 0.48 | 0.03 | 0.23 | 0.04 | -0.23 | -0.25 | -0.24 | -0.25 | 0.17 | 0.28 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -0.75 | -10.77% | 4.19% | 33.2% |
| 2 | -0.64 | -0.30 | -5.07% | 2.46% | 19.5% |
| 5 | -0.46 | -0.19 | -3.11% | 1.61% | 12.8% |
| 10 | -0.50 | -0.22 | -2.45% | 1.10% | 8.7% |
| 20 | -0.45 | -0.18 | -1.68% | 0.74% | 5.9% |
| 40 | -0.25 | 0.00 | -0.77% | 0.53% | 4.2% |
| 60 | -0.14 | 0.11 | -0.39% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.00 | -0.01 | 0.04 | 0.04 | 0.05 | 0.07 | 0.07 | 0.03 | 0.01 | 0.00 | 0.05 | -0.01 | 0.01 | -0.01 | 0.01 | 0.01 | 0.02 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.44 | -0.73 | -1.40 | -2.08 | -0.44 | -0.73 |
| 2013 | -0.19 | -0.20 | -0.52 | -0.60 | -1.24 | -0.20 | -0.52 |
| 2014 | 0.24 | 1.51 | 1.25 | 0.18 | -0.12 | 1.51 | 1.25 |
| 2015 | -0.13 | 0.63 | 0.40 | -2.83 | -3.42 | 0.63 | 0.40 |
| 2016 | 0.11 | -0.50 | -0.78 | -0.43 | -1.01 | -0.50 | -0.78 |
| 2017 | -0.24 | -1.01 | -1.28 | -1.81 | -2.36 | -1.01 | -1.28 |
| 2018 | 0.10 | 1.47 | 1.21 | -1.29 | -2.04 | 1.47 | 1.21 |
| 2019 | 0.03 | -0.62 | -0.86 | 0.33 | -0.32 | -0.62 | -0.86 |
| 2020 | 0.10 | -0.01 | -0.21 | -0.51 | -1.04 | -0.01 | -0.21 |
| 2021 | 0.14 | 0.14 | -0.08 | -0.83 | -1.39 | 0.14 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -175% of the gross P&L (25% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.31% against 0.31%).
- Against the market: long side 0.78% a year (Sharpe 0.37), short side -0.49% (Sharpe -0.21; positive = its names lagged the market); long share 267%. Raw: long 8.65%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.08% | -0.07 | 0.21 |
| mid | 82% | 0.25% | 0.16 | 0.32 |
| high | 45% | 0.14% | 0.07 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.189% | 61.4% | 225 |
| CCXI@2012-02-08 | CCXI | 0.143% | 46.5% | 165 |
| ETSY@2015-04-16 | ETSY | 0.139% | 45.2% | 1216 |
| TSLA@2010-06-29 | TSLA | 0.137% | 44.5% | 2502 |
| ENDP@2004-01-02 | ENDP | -0.123% | -39.9% | 1865 |
| DKS@2004-01-02 | DKS | -0.119% | -38.6% | 2511 |
| CLVS@2011-11-16 | CLVS | 0.117% | 38.1% | 1678 |
| MFRM@2011-11-18 |  | -0.107% | -34.7% | 960 |
| PTCT@2013-06-20 | PTCT | -0.101% | -32.7% | 1473 |
| AREX@2007-11-08 | AREX | 0.099% | 32.0% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00867 | 114.4% | -0.9919% | -32.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00999 | -92.8% | 0.9262% | 30.1% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01197 | -55.0% | 0.6581% | 21.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00669 | 96.0% | 0.6420% | 20.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00325 | 193.5% | 0.6286% | 20.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01187 | -51.9% | 0.6156% | 20.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00907 | 67.6% | 0.6131% | 19.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01085 | 51.2% | -0.5560% | -18.1% |  |
| 2018-06-20 | ANIK@2004-01-02 | ANIK | 0.01477 | -37.6% | -0.5556% | -18.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00634 | 72.9% | -0.4618% | -15.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.75

- Top 1% of name-days: 101% of the gross P&L (16% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.92 (return a year -6.80% against -6.35%).
- Against the market: long side -2.43% a year (Sharpe -0.40), short side -3.91% (Sharpe -0.52; positive = its names lagged the market); long share 38%. Raw: long 4.75%, short -11.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -2.30% | -0.59 | 0.17 |
| mid | 39% | -2.45% | -0.51 | 0.30 |
| high | 25% | -1.60% | -0.25 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | 0.812% | -12.8% | 29 |
| VRX@2004-01-02 | BHC | -0.576% | 9.1% | 150 |
| NTCT@2004-01-02 | NTCT | -0.422% | 6.6% | 103 |
| ICPT@2012-10-11 | ICPT | -0.345% | 5.4% | 180 |
| MDV@2006-03-15 | MDVN | 0.342% | -5.4% | 63 |
| WVE@2015-11-11 | WVE | -0.339% | 5.3% | 41 |
| MBLY@2014-08-01 | MBLY | -0.338% | 5.3% | 52 |
| HZNP@2011-07-28 | HZNP | -0.321% | 5.1% | 82 |
| TK@2004-01-02 | TK | 0.316% | -5.0% | 62 |
| ZFGN@2014-06-19 | ZFGN | -0.313% | 4.9% | 48 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.12574 | -92.8% | 11.6636% | -18.4% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.13125 | 51.2% | -6.7265% | 10.6% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.08037 | -40.7% | 3.2682% | -5.2% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.05173 | -49.5% | -2.5588% | 4.0% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | 0.14417 | -16.4% | -2.3599% | 3.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.04609 | -50.7% | -2.3372% | 3.7% |  |
| 2017-09-21 | ICPT@2012-10-11 | ICPT | 0.09324 | -24.9% | -2.3206% | 3.7% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.11691 | 18.9% | -2.2137% | 3.5% |  |
| 2014-12-19 | BAS@2005-12-09 | BAS | -0.08690 | 25.5% | -2.2135% | 3.5% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.10425 | -21.0% | -2.1852% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.04 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **93,963**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
