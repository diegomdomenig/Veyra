# r2_an78_sr_defended_drop__half

As main with a maintained / no-action target cut smaller than half the fall (dT > 0.5 ar[d]) counted as a defence.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1785% / 24% / 557% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.10 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.27 | -0.25 |
| residual Sharpe after momentum and reversal | -0.19 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.18 |
| rank IC x 100 | 0.01 | -0.00 |
| IC t-stat | 0.16 | -0.05 |
| P&L t-stat, gross, unsmoothed | -0.88 | -0.84 |
| Sharpe, gross, best-net half-life | 0.01 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **-0.19** | 0.26 | -0.00 | 0.23 |
| unsmoothed (h0) | -0.27 | -0.29 | 0.20 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.21 | -0.03 | 0.02 | 0.05 | 0.46 | -0.00 | 0.23 | 0.02 | -0.24 | -0.23 | -0.26 | -0.25 | 0.18 | 0.26 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.27 | -6.22% | 4.01% | 31.8% |
| 2 | -0.51 | -0.12 | -3.42% | 2.35% | 18.6% |
| 5 | -0.46 | -0.14 | -2.64% | 1.60% | 12.7% |
| 10 | -0.60 | -0.28 | -2.57% | 1.11% | 8.8% |
| 20 | -0.52 | -0.22 | -1.73% | 0.74% | 5.9% |
| 40 | -0.36 | -0.08 | -1.00% | 0.52% | 4.2% |
| 60 | -0.27 | 0.01 | -0.68% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.03 | -0.01 | 0.02 | 0.04 | 0.00 | 0.02 | 0.01 | 0.05 | 0.03 | -0.00 | 0.02 | -0.02 | -0.02 | -0.02 | -0.05 | -0.06 | -0.04 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -1.16 | -1.47 | -0.14 | -0.84 | -1.16 | -1.47 |
| 2013 | -0.03 | 0.11 | -0.29 | -0.83 | -1.72 | 0.11 | -0.29 |
| 2014 | 0.10 | 1.64 | 1.36 | 0.66 | 0.28 | 1.64 | 1.36 |
| 2015 | 0.03 | -0.70 | -0.96 | -1.81 | -2.32 | -0.70 | -0.96 |
| 2016 | -0.30 | -0.44 | -0.74 | -0.96 | -1.68 | -0.44 | -0.74 |
| 2017 | -0.13 | 0.77 | 0.50 | -1.63 | -2.23 | 0.77 | 0.50 |
| 2018 | -0.15 | 0.63 | 0.34 | -0.96 | -1.70 | 0.63 | 0.34 |
| 2019 | 0.14 | -0.12 | -0.38 | 0.16 | -0.62 | -0.12 | -0.38 |
| 2020 | 0.12 | -0.33 | -0.57 | 0.26 | -0.30 | -0.33 | -0.57 |
| 2021 | 0.09 | -0.21 | -0.48 | 1.58 | 1.04 | -0.21 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -1785% of the gross P&L (24% of the absolute contributions); top 10 names: 557%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.08% against 0.01%).
- Against the market: long side 0.13% a year (Sharpe 0.06), short side -0.12% (Sharpe -0.06; positive = its names lagged the market); long share 5343%. Raw: long 8.00%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 417% | 0.05% | 0.05 | 0.22 |
| mid | 1154% | 0.15% | 0.10 | 0.33 |
| high | -1470% | -0.19% | -0.11 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.203% | 1575.7% | 270 |
| PBYI@2012-10-19 | PBYI | -0.124% | -957.9% | 1845 |
| TSLA@2010-06-29 | TSLA | 0.115% | 893.8% | 2505 |
| ENDP@2004-01-02 | ENDP | -0.113% | -877.2% | 1865 |
| EPZM@2013-05-31 | EPZM | -0.083% | -644.1% | 885 |
| PTCT@2013-06-20 | PTCT | -0.083% | -642.4% | 1473 |
| SAGE@2014-07-18 | SAGE | 0.080% | 617.7% | 1081 |
| CLVS@2011-11-16 | CLVS | 0.076% | 591.7% | 1678 |
| WDC@2004-01-02 | WDC | -0.076% | -587.3% | 2517 |
| ETSY@2015-04-16 | ETSY | 0.076% | 586.9% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01184 | -92.8% | 1.0986% | 852.2% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00261 | 295.4% | -0.7713% | -598.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00362 | 193.5% | 0.7005% | 543.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01160 | -55.0% | 0.6381% | 495.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01235 | 51.2% | -0.6329% | -490.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01197 | -51.9% | 0.6208% | 481.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01182 | 52.5% | 0.6205% | 481.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00517 | 114.4% | -0.5909% | -458.3% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01142 | 49.0% | 0.5592% | 433.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00741 | 67.6% | 0.5007% | 388.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 70% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -2.23% against -1.97%).
- Against the market: long side -0.78% a year (Sharpe -0.14), short side -1.17% (Sharpe -0.19; positive = its names lagged the market); long share 40%. Raw: long 6.88%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -0.77% | -0.19 | 0.20 |
| mid | 54% | -1.05% | -0.25 | 0.32 |
| high | 7% | -0.14% | -0.03 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FXCM@2010-12-02 | FXCM | -0.650% | 33.1% | 25 |
| SOLR@2008-07-24 | GTAT | 0.604% | -30.7% | 44 |
| EB@2018-09-20 | EB | 0.485% | -24.7% | 42 |
| VRX@2004-01-02 | BHC | -0.436% | 22.2% | 182 |
| ICPT@2012-10-11 | ICPT | -0.380% | 19.3% | 213 |
| MDV@2006-03-15 | MDVN | 0.329% | -16.7% | 84 |
| TK@2004-01-02 | TK | 0.294% | -15.0% | 63 |
| PCTY@2014-03-19 | PCTY | -0.248% | 12.6% | 63 |
| MRVL@2004-01-02 | MRVL | 0.247% | -12.5% | 228 |
| MBLY@2014-08-01 | MBLY | -0.245% | 12.5% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.09588 | -92.8% | 8.8941% | -45.3% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.11086 | 45.6% | -5.0581% | 25.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.07923 | 51.2% | -4.0606% | 20.7% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.33700 | 9.5% | 3.2176% | -16.4% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.09422 | 33.0% | -3.1139% | 15.9% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.10923 | -21.0% | -2.2896% | 11.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02609 | 87.0% | 2.2699% | -11.6% |  |
| 2021-04-16 | THLD@2005-02-04 | MTEM | 0.31993 | -6.8% | -2.1672% | 11.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.04033 | -50.7% | -2.0452% | 10.4% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | 0.11296 | 17.9% | 2.0227% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.04 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **93,921**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
