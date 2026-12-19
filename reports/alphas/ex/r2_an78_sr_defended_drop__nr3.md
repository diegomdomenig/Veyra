# r2_an78_sr_defended_drop__nr3

As main plus covered shocks (NB[d-1] >= 3 brokers) with no analyst item in d .. d+2 as a third state at 0 (live, between defended and capitulated).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.09 / -0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1189% / 20% / -457% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.54 | -0.41 |
| residual Sharpe after momentum and reversal | -0.26 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.06 |
| rank IC x 100 | -0.01 | 0.10 |
| IC t-stat | -0.12 | 1.79 |
| P&L t-stat, gross, unsmoothed | -1.74 | -1.25 |
| Sharpe, gross, best-net half-life | -0.05 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.05 | **-0.26** | 0.23 | -0.01 | 0.26 |
| unsmoothed (h0) | -0.54 | -0.58 | 0.20 | -0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.24 | -0.03 | 0.03 | 0.06 | 0.48 | 0.01 | 0.22 | 0.04 | -0.27 | -0.24 | -0.25 | -0.25 | 0.21 | 0.30 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.32 | -0.54 | -6.24% | 3.41% | 27.0% |
| 2 | -0.99 | -0.44 | -4.34% | 2.15% | 17.0% |
| 5 | -0.84 | -0.36 | -3.12% | 1.51% | 12.0% |
| 10 | -0.78 | -0.34 | -2.31% | 1.06% | 8.4% |
| 20 | -0.63 | -0.23 | -1.53% | 0.72% | 5.7% |
| 40 | -0.46 | -0.11 | -0.99% | 0.51% | 4.0% |
| 60 | -0.39 | -0.05 | -0.79% | 0.43% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 | -0.01 | -0.02 | -0.01 | -0.03 | -0.03 | -0.03 | -0.04 | -0.05 | -0.09 | -0.07 | -0.10 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -1.32 | -1.66 | 0.39 | -0.43 | -1.32 | -1.66 |
| 2013 | -0.05 | 0.62 | 0.15 | -0.22 | -1.25 | 0.62 | 0.15 |
| 2014 | -0.14 | 1.89 | 1.52 | 0.48 | -0.13 | 1.89 | 1.52 |
| 2015 | -0.06 | -0.74 | -1.10 | -2.01 | -2.85 | -0.74 | -1.10 |
| 2016 | -0.15 | -0.98 | -1.41 | -1.48 | -2.38 | -0.98 | -1.41 |
| 2017 | -0.01 | 0.89 | 0.52 | -0.73 | -1.53 | 0.89 | 0.52 |
| 2018 | 0.12 | -0.36 | -0.71 | -1.36 | -2.20 | -0.36 | -0.71 |
| 2019 | 0.06 | -0.55 | -0.86 | -0.64 | -1.56 | -0.55 | -0.86 |
| 2020 | 0.08 | -0.38 | -0.65 | -0.73 | -1.34 | -0.38 | -0.65 |
| 2021 | -0.04 | 0.75 | 0.45 | 0.25 | -0.46 | 0.75 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.05

- Top 1% of name-days: 1189% of the gross P&L (20% of the absolute contributions); top 10 names: -457%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.17% against -0.10%).
- Against the market: long side 0.09% a year (Sharpe 0.05), short side -0.19% (Sharpe -0.11; positive = its names lagged the market); long share -83%. Raw: long 7.95%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 246% | -0.25% | -0.26 | 0.23 |
| mid | -279% | 0.28% | 0.23 | 0.34 |
| high | 133% | -0.13% | -0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.134% | -133.0% | 270 |
| TSLA@2010-06-29 | TSLA | 0.132% | -131.1% | 2517 |
| ENDP@2004-01-02 | ENDP | -0.064% | 63.7% | 1874 |
| SAGE@2014-07-18 | SAGE | 0.061% | -60.8% | 1081 |
| MFRM@2011-11-18 |  | -0.057% | 56.3% | 960 |
| MU@2004-01-02 | MU | 0.053% | -52.5% | 2517 |
| CCw@2015-06-19 | CC | 0.053% | -52.3% | 1380 |
| ADBE@2004-01-02 | ADBE | 0.049% | -49.2% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.049% | -48.9% | 2517 |
| ETSY@2015-04-16 | ETSY | 0.049% | -48.8% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00772 | -92.8% | 0.7157% | -71.3% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00166 | 295.4% | 0.4904% | -48.9% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.00916 | 49.0% | 0.4483% | -44.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00774 | -55.0% | 0.4255% | -42.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00798 | -51.9% | 0.4137% | -41.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00803 | 51.2% | -0.4116% | 41.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00337 | 114.4% | -0.3856% | 38.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00538 | -60.6% | -0.3262% | 32.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00168 | 193.5% | 0.3255% | -32.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.00586 | 52.5% | 0.3074% | -30.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.54

- Top 1% of name-days: 75% of the gross P&L (18% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.59 (return a year -2.58% against -2.58%).
- Against the market: long side -1.34% a year (Sharpe -0.34), short side -1.22% (Sharpe -0.29; positive = its names lagged the market); long share 52%. Raw: long 6.52%, short -9.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -1.48% | -0.59 | 0.22 |
| mid | 8% | -0.22% | -0.07 | 0.34 |
| high | 34% | -0.88% | -0.28 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.370% | -14.3% | 63 |
| EB@2018-09-20 | EB | 0.345% | -13.4% | 42 |
| VRX@2004-01-02 | BHC | -0.203% | 7.9% | 369 |
| VVUS@2004-01-02 | VVUS | -0.172% | 6.7% | 194 |
| ARCT@2017-11-16 | ARCT | -0.172% | 6.6% | 42 |
| LBIO@2015-02-26 | IOVA | -0.167% | 6.5% | 105 |
| ICPT@2012-10-11 | ICPT | -0.167% | 6.5% | 344 |
| TK@2004-01-02 | TK | 0.160% | -6.2% | 135 |
| MDV@2006-03-15 | MDVN | 0.158% | -6.1% | 164 |
| FSLR@2006-11-17 | FSLR | 0.154% | -6.0% | 595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.04497 | -92.8% | 4.1710% | -16.2% | yes |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.03731 | 51.2% | -1.9122% | 7.4% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.05015 | 35.6% | -1.7877% | 6.9% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.04624 | 35.7% | -1.6510% | 6.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01801 | 87.0% | 1.5670% | -6.1% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.03367 | -40.7% | 1.3692% | -5.3% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02620 | -50.7% | -1.3287% | 5.2% |  |
| 2018-07-24 | NVRO@2014-11-06 | NVRO | -0.05029 | -26.3% | 1.3226% | -5.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01735 | 74.6% | -1.2938% | 5.0% |  |
| 2020-05-18 | EB@2018-09-20 | EB | 0.05129 | 24.6% | 1.2603% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.13 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **93,935**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
