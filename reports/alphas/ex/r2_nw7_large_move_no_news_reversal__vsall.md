# r2_nw7_large_move_no_news_reversal__vsall

Main score traded against the market: ungated, every other universe name scores 0 (decayed over k+1 .. k+10).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.00 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 17% / -2% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0065 / 2.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.96% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.57 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.41 | 0.28 |
| residual Sharpe after momentum and reversal | 0.61 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.67 |
| rank IC x 100 | -0.09 | 0.15 |
| IC t-stat | -0.65 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.88 |
| Sharpe, gross, best-net half-life | 0.88 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.18 |
| best-net half-life | 20 | 40 |
| style R² | 0.30 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.88 | **0.61** | -0.03 | 0.24 | 0.21 |
| unsmoothed (h0) | 0.41 | -0.13 | 0.06 | 0.54 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.20 | -0.03 | -0.06 | 0.05 | 0.17 | -0.05 | -0.44 | 0.07 | -0.17 | 0.07 | 0.15 | 0.18 | 0.15 | 0.08 | 0.30 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.41 | -3.03% | 4.11% | 32.7% |
| 2 | -0.43 | 0.58 | -1.32% | 2.82% | 22.4% |
| 5 | -0.15 | 0.68 | -0.41% | 1.96% | 15.5% |
| 10 | 0.12 | 0.83 | 0.26% | 1.36% | 10.8% |
| 20 | 0.29 | 0.88 | 0.57% | 0.92% | 7.3% |
| 40 | 0.28 | 0.78 | 0.52% | 0.66% | 5.2% |
| 60 | 0.23 | 0.69 | 0.41% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.13 | -0.08 | -0.14 | -0.10 | -0.10 | -0.06 | 0.02 | 0.04 | 0.05 | -0.04 | -0.18 | -0.21 | -0.09 | -0.10 | -0.03 | -0.12 | -0.23 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.40 | 0.52 | 1.23 | -0.84 | 1.40 | 0.52 |
| 2013 | -0.60 | -0.23 | -1.19 | -0.90 | -3.41 | -0.23 | -1.19 |
| 2014 | -0.34 | 0.34 | -0.31 | -0.76 | -2.41 | 0.34 | -0.31 |
| 2015 | 0.11 | 1.06 | 0.43 | 0.59 | -1.08 | 1.06 | 0.43 |
| 2016 | 0.22 | 0.12 | -0.58 | 0.04 | -1.49 | 0.12 | -0.58 |
| 2017 | -0.07 | -0.08 | -0.79 | -1.15 | -2.73 | -0.08 | -0.79 |
| 2018 | 0.12 | 0.89 | 0.01 | 2.51 | 0.56 | 0.89 | 0.01 |
| 2019 | -0.04 | 1.94 | 1.30 | -1.05 | -2.47 | 1.94 | 1.30 |
| 2020 | -0.30 | 0.90 | 0.57 | 1.21 | 0.52 | 0.90 | 0.57 |
| 2021 | 0.30 | 2.44 | 1.87 | 1.46 | 0.24 | 2.44 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.88

- Top 1% of name-days: -13% of the gross P&L (17% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.90% against 1.74%).
- Against the market: long side 0.79% a year (Sharpe 0.62), short side 0.96% (Sharpe 0.79; positive = its names lagged the market); long share 45%. Raw: long 8.65%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.39% | 0.36 | 0.37 |
| mid | 48% | 0.83% | 0.74 | 0.34 |
| high | 30% | 0.52% | 0.64 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.055% | -3.1% | 1491 |
| MSTR@2004-01-02 | MSTR | -0.051% | -2.9% | 2517 |
| BTE@2006-03-27 | BTE | -0.044% | -2.5% | 984 |
| KMRT@2004-01-02 | SHLD | 0.042% | 2.4% | 1490 |
| BE@2018-07-25 | BE | -0.040% | -2.3% | 547 |
| SSW@2005-08-09 | ATCO | 0.040% | 2.3% | 2517 |
| SA@2004-04-20 | SA | 0.038% | 2.2% | 2392 |
| X@2004-01-02 | X | -0.038% | -2.2% | 2517 |
| TMSTw@2014-06-19 | TMST | 0.036% | 2.1% | 1174 |
| ICPT@2012-10-11 | ICPT | 0.035% | 2.0% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00880 | 41.2% | -0.3622% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00209 | 172.2% | -0.3594% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 230.9% | -0.3555% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00263 | 95.2% | -0.2500% | -1.4% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00675 | 34.8% | -0.2351% | -1.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00244 | 95.9% | 0.2345% | 1.3% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00348 | -60.0% | -0.2086% | -1.2% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00290 | -69.3% | -0.2010% | -1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00228 | -84.5% | 0.1928% | 1.1% | yes |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00532 | 36.2% | 0.1926% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -79% of the gross P&L (31% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.59% against 1.33%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 1.35% (Sharpe 0.57; positive = its names lagged the market); long share -1%. Raw: long 7.93%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.17% | -0.08 | 0.38 |
| mid | 48% | 0.64% | 0.35 | 0.34 |
| high | 64% | 0.86% | 0.68 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.116% | 8.7% | 1887 |
| ALLO@2018-10-11 | ALLO | -0.110% | -8.2% | 542 |
| CVT@2013-08-09 |  | -0.093% | -7.0% | 295 |
| PCRX@2011-02-03 | PCRX | -0.075% | -5.7% | 2344 |
| MSTR@2004-01-02 | MSTR | -0.072% | -5.4% | 2514 |
| ZGNX@2010-11-23 | ZGNX | -0.072% | -5.4% | 1571 |
| DNJR@2018-03-20 | BTBT | -0.070% | -5.3% | 190 |
| ATRO@2004-01-02 | ATRO | 0.069% | 5.2% | 1887 |
| MWK@2019-06-12 | ATER | -0.066% | -4.9% | 169 |
| OSG@2004-01-02 | OSG | -0.066% | -4.9% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01305 | 65.4% | -0.8534% | -6.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00441 | 172.2% | -0.7603% | -5.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00365 | 193.5% | -0.7062% | -5.3% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.01815 | 36.0% | -0.6528% | -4.9% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.01576 | 33.8% | -0.5328% | -4.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00613 | 85.3% | -0.5233% | -3.9% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.00695 | -63.6% | 0.4418% | 3.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00497 | -87.3% | -0.4344% | -3.3% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00696 | -62.2% | -0.4326% | -3.3% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00904 | -46.8% | -0.4231% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **54,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
