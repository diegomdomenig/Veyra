# r2_fq16_loss_firm_rd_driven__gp

Gross profit / average assets among loss firms: is there a product (variant c).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.56 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.64 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 13% / 12% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 4.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 2.60% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.16% / 0.17% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.61 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.45 | 0.50 |
| residual Sharpe after momentum and reversal | 0.56 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.65 |
| rank IC x 100 | 0.83 | 0.94 |
| IC t-stat | 4.41 | 4.69 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.51 |
| Sharpe, gross, best-net half-life | 0.59 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.50 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.59 | **0.56** | 0.20 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.45 | 0.43 | 0.20 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | -0.06 | 0.02 | 0.02 | -0.06 | 0.10 | 0.04 | 0.16 | 0.06 | -0.18 | -0.25 | -0.03 | -0.12 | 0.10 | 0.11 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.45 | 1.86% | 0.60% | 4.8% |
| 2 | 0.33 | 0.46 | 1.95% | 0.53% | 4.2% |
| 5 | 0.31 | 0.44 | 1.85% | 0.51% | 4.0% |
| 10 | 0.31 | 0.44 | 1.81% | 0.50% | 3.9% |
| 20 | 0.34 | 0.47 | 1.99% | 0.49% | 3.9% |
| 40 | 0.47 | 0.59 | 2.60% | 0.47% | 3.7% |
| 60 | 0.39 | 0.52 | 2.10% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.83 | 0.81 | 0.83 | 0.82 | 0.81 | 0.79 | 0.76 | 0.75 | 0.72 | 0.73 | 0.74 | 0.76 | 0.77 | 0.74 | 0.74 | 0.74 | 0.74 | 0.78 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.48 | 0.61 | 0.50 | 0.44 | 0.31 | 0.61 | 0.50 |
| 2013 | -0.00 | -1.00 | -1.15 | -1.25 | -1.42 | -1.00 | -1.15 |
| 2014 | 1.66 | 1.58 | 1.46 | 1.62 | 1.50 | 1.58 | 1.46 |
| 2015 | -0.14 | 0.29 | 0.14 | -0.35 | -0.51 | 0.29 | 0.14 |
| 2016 | 0.06 | -0.53 | -0.66 | -0.45 | -0.58 | -0.53 | -0.66 |
| 2017 | 0.73 | 0.54 | 0.43 | 0.76 | 0.63 | 0.54 | 0.43 |
| 2018 | 1.90 | 2.97 | 2.84 | 2.80 | 2.66 | 2.97 | 2.84 |
| 2019 | 0.97 | 0.23 | 0.10 | 0.32 | 0.19 | 0.23 | 0.10 |
| 2020 | 0.42 | 0.21 | 0.05 | -0.29 | -0.47 | 0.21 | 0.05 |
| 2021 | 1.34 | 0.81 | 0.67 | 0.55 | 0.39 | 0.81 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.59

- Top 1% of name-days: -34% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 3.33% against 3.33%).
- Against the market: long side 3.16% a year (Sharpe 0.51), short side 0.17% (Sharpe 0.03; positive = its names lagged the market); long share 95%. Raw: long 11.00%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 2.30% | 0.64 | 0.40 |
| mid | 20% | 0.65% | 0.21 | 0.37 |
| high | 11% | 0.38% | 0.14 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.479% | -14.4% | 557 |
| REGN@2004-01-02 | REGN | 0.355% | 10.7% | 223 |
| DXCM@2005-04-14 | DXCM | 0.310% | 9.3% | 2086 |
| AEGR@2010-10-22 | AEGR | -0.308% | -9.3% | 524 |
| ZGNX@2010-11-23 | ZGNX | -0.287% | -8.6% | 691 |
| PANW@2012-07-20 | PANW | 0.268% | 8.1% | 2081 |
| RNG@2013-09-27 | RNG | 0.267% | 8.0% | 1616 |
| AVN@2004-01-02 |  | 0.264% | 8.0% | 189 |
| ASTM@2004-01-02 | VCEL | 0.257% | 7.7% | 726 |
| PCRX@2011-02-03 | PCRX | -0.250% | -7.5% | 1329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01225 | 172.2% | -2.1094% | -6.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01330 | 151.2% | -2.0104% | -6.1% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.05055 | 38.4% | -1.9428% | -5.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02091 | -92.8% | 1.9400% | 5.8% | yes |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.03629 | -49.8% | -1.8059% | -5.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.02031 | 85.3% | 1.7323% | 5.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01726 | 97.6% | -1.6846% | -5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00906 | 170.8% | -1.5481% | -4.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01947 | -55.0% | 1.0710% | 3.2% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.02073 | 51.2% | -1.0626% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -97% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.84% against 2.71%).
- Against the market: long side 2.57% a year (Sharpe 0.39), short side 0.15% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 10.41%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 2.69% | 0.70 | 0.41 |
| mid | -7% | -0.18% | -0.05 | 0.37 |
| high | 7% | 0.19% | 0.06 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.537% | -19.9% | 557 |
| DXCM@2005-04-14 | DXCM | 0.344% | 12.7% | 2006 |
| AEGR@2010-10-22 | AEGR | -0.328% | -12.1% | 524 |
| AVN@2004-01-02 |  | 0.299% | 11.0% | 189 |
| SPWRA@2008-09-30 | SPWR | -0.294% | -10.9% | 1609 |
| PANW@2012-07-20 | PANW | 0.293% | 10.8% | 2081 |
| ZGNX@2010-11-23 | ZGNX | -0.282% | -10.4% | 611 |
| RNG@2013-09-27 | RNG | 0.277% | 10.2% | 1616 |
| GME@2004-01-02 | GME | 0.267% | 9.9% | 544 |
| FSLR@2006-11-17 | FSLR | -0.265% | -9.8% | 1005 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01592 | 151.2% | -2.4074% | -8.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02212 | 97.6% | -2.1599% | -8.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.05583 | 38.4% | -2.1460% | -7.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.04077 | -49.8% | -2.0290% | -7.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01163 | 172.2% | -2.0027% | -7.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01154 | 170.8% | -1.9703% | -7.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02076 | -92.8% | 1.9253% | 7.1% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.02228 | 85.3% | 1.9008% | 7.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.01578 | 82.2% | 1.2969% | 4.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.02287 | -51.9% | 1.1861% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.18 | 0.51 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **29,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
