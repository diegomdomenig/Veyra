# r2_pm42_signed_volume_co__xmom

Main with plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.15 |
| residual Sharpe after momentum and reversal | 0.01 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.24 |
| rank IC x 100 | 0.27 | 0.30 |
| IC t-stat | 2.73 | 2.36 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.47 |
| Sharpe, gross, best-net half-life | 0.31 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.01** | 0.44 | -0.00 | 0.68 |
| unsmoothed (h0) | 0.24 | 0.05 | 0.28 | -0.03 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.09 | 0.02 | -0.03 | -0.08 | 0.72 | -0.03 | 0.26 | 0.23 | -0.33 | -0.30 | -0.25 | -0.19 | 0.26 | 0.62 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.26 | 0.24 | -8.00% | 8.21% | 65.2% |
| 2 | -1.33 | 0.15 | -2.95% | 3.03% | 24.1% |
| 5 | -0.64 | 0.14 | -1.51% | 1.60% | 12.7% |
| 10 | -0.31 | 0.19 | -0.75% | 0.95% | 7.6% |
| 20 | -0.11 | 0.24 | -0.27% | 0.61% | 4.8% |
| 40 | -0.00 | 0.28 | -0.01% | 0.44% | 3.5% |
| 60 | 0.05 | 0.31 | 0.12% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.23 | 0.27 | 0.27 | 0.23 | 0.22 | 0.23 | 0.24 | 0.33 | 0.28 | 0.29 | 0.32 | 0.29 | 0.29 | 0.32 | 0.28 | 0.38 | 0.40 | 0.36 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.04 | -0.38 | -1.75 | -8.91 | 0.04 | -0.38 |
| 2013 | 0.05 | 0.22 | -0.26 | -0.45 | -8.32 | 0.22 | -0.26 |
| 2014 | 0.05 | -0.79 | -1.21 | -0.19 | -6.77 | -0.79 | -1.21 |
| 2015 | 0.62 | 1.34 | 1.10 | 0.76 | -3.55 | 1.34 | 1.10 |
| 2016 | -0.15 | -1.19 | -1.52 | -0.62 | -6.32 | -1.19 | -1.52 |
| 2017 | 0.53 | 0.90 | 0.61 | 1.79 | -3.36 | 0.90 | 0.61 |
| 2018 | 0.48 | 1.27 | 0.96 | 1.11 | -4.00 | 1.27 | 0.96 |
| 2019 | 0.20 | -1.22 | -1.53 | -0.35 | -5.50 | -1.22 | -1.53 |
| 2020 | 0.41 | 0.11 | -0.05 | -0.09 | -2.59 | 0.11 | -0.05 |
| 2021 | 0.76 | 1.81 | 1.57 | 1.47 | -2.51 | 1.81 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -69% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.68% against 0.76%).
- Against the market: long side 0.75% a year (Sharpe 0.57), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.61%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.32 |
| mid | 45% | 0.34% | 0.31 | 0.33 |
| high | 55% | 0.42% | 0.35 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.066% | 8.7% | 2285 |
| ARWR@2004-09-03 | ARWR | -0.058% | -7.6% | 1202 |
| FOSL@2004-01-02 | FOSL | 0.050% | 6.6% | 2053 |
| SOLR@2008-07-24 |  | 0.047% | 6.3% | 506 |
| HTI@2004-11-01 | HALO | 0.044% | 5.8% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.042% | -5.5% | 762 |
| WFR@2004-01-02 | SUNE | -0.042% | -5.5% | 671 |
| STRP@2013-08-01 |  | -0.037% | -4.9% | 338 |
| CWEI@2004-01-02 |  | 0.037% | 4.9% | 1340 |
| NVDA@2004-01-02 | NVDA | 0.036% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00273 | 145.0% | -0.3958% | -5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00152 | 168.1% | 0.2547% | 3.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00298 | 76.3% | -0.2275% | -3.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00236 | 88.3% | 0.2081% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00113 | 170.8% | -0.1935% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00143 | 134.8% | 0.1931% | 2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00154 | 124.5% | 0.1916% | 2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 130.4% | -0.1895% | -2.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00209 | 84.4% | 0.1765% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00114 | 151.2% | -0.1724% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -88% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.32% against 0.46%).
- Against the market: long side 0.69% a year (Sharpe 0.68), short side -0.23% (Sharpe -0.19; positive = its names lagged the market); long share 149%. Raw: long 8.56%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.03% | 0.03 | 0.32 |
| mid | 44% | 0.20% | 0.22 | 0.33 |
| high | 50% | 0.23% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.038% | -8.4% | 671 |
| ARWR@2004-09-03 | ARWR | -0.035% | -7.5% | 1202 |
| CLVS@2011-11-16 | CLVS | 0.034% | 7.5% | 1686 |
| SRNE@2013-10-25 | SRNE | 0.032% | 7.1% | 658 |
| ECYT@2011-02-04 |  | -0.032% | -6.9% | 758 |
| CWEI@2004-01-02 |  | 0.031% | 6.8% | 1340 |
| MBI@2004-01-02 | MBI | -0.031% | -6.7% | 2517 |
| MRTX@2013-07-15 | MRTX | -0.029% | -6.3% | 967 |
| HIBB@2004-01-02 | HIBB | 0.029% | 6.3% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.029% | 6.3% | 361 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00171 | 145.0% | -0.2480% | -5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00121 | 172.2% | 0.2084% | 4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00118 | 168.1% | 0.1978% | 4.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00178 | 97.6% | 0.1741% | 3.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00132 | 124.5% | 0.1646% | 3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1609% | 3.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00214 | 74.6% | 0.1597% | 3.5% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00212 | 71.9% | 0.1526% | 3.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00242 | -61.8% | 0.1494% | 3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00097 | 151.2% | -0.1465% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.24 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **36,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
