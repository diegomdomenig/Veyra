# r2_ow38_cost_basis_overhang__m4

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; cost window 4 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 18% / 20% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.37% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.02% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.24 |
| residual Sharpe after momentum and reversal | 0.59 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.35 |
| rank IC x 100 | 0.17 | 0.37 |
| IC t-stat | 1.26 | 2.06 |
| P&L t-stat, gross, unsmoothed | -1.02 | -0.75 |
| Sharpe, gross, best-net half-life | 0.55 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.59** | 0.64 | -0.14 | 0.63 |
| unsmoothed (h0) | -0.37 | -0.10 | 0.36 | -0.63 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.32 | -0.07 | 0.09 | -0.02 | -0.27 | 0.68 | 0.10 | 0.31 | 0.36 | -0.38 | -0.34 | -0.19 | -0.19 | 0.20 | 0.73 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.37 | -4.26% | 2.51% | 19.9% |
| 2 | -0.62 | -0.25 | -2.37% | 1.17% | 9.3% |
| 5 | -0.41 | -0.12 | -1.52% | 0.83% | 6.6% |
| 10 | -0.19 | 0.05 | -0.70% | 0.65% | 5.1% |
| 20 | 0.05 | 0.26 | 0.19% | 0.52% | 4.1% |
| 40 | 0.26 | 0.44 | 0.96% | 0.44% | 3.5% |
| 60 | 0.37 | 0.55 | 1.37% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.21 | 0.24 | 0.28 | 0.27 | 0.29 | 0.32 | 0.33 | 0.35 | 0.37 | 0.36 | 0.39 | 0.42 | 0.46 | 0.45 | 0.46 | 0.47 | 0.48 | 0.51 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | -0.60 | -0.84 | -2.83 | -4.10 | -0.60 | -0.84 |
| 2013 | 0.39 | 1.69 | 1.44 | 1.49 | 0.30 | 1.69 | 1.44 |
| 2014 | -0.09 | 1.69 | 1.47 | 0.54 | -0.30 | 1.69 | 1.47 |
| 2015 | 0.24 | 1.75 | 1.57 | 0.31 | -0.55 | 1.75 | 1.57 |
| 2016 | -0.28 | -1.25 | -1.47 | -0.75 | -1.63 | -1.25 | -1.47 |
| 2017 | -0.13 | 0.88 | 0.66 | -0.19 | -1.29 | 0.88 | 0.66 |
| 2018 | 0.58 | 1.24 | 1.03 | 0.07 | -1.01 | 1.24 | 1.03 |
| 2019 | 0.17 | -0.35 | -0.57 | -0.52 | -1.59 | -0.35 | -0.57 |
| 2020 | 0.71 | 0.00 | -0.12 | -0.96 | -1.30 | 0.00 | -0.12 |
| 2021 | 0.71 | 1.22 | 1.08 | -0.39 | -0.89 | 1.22 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -93% of the gross P&L (18% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.95% against 2.04%).
- Against the market: long side 1.02% a year (Sharpe 0.50), short side 1.02% (Sharpe 0.34; positive = its names lagged the market); long share 50%. Raw: long 8.87%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.25% | 0.16 | 0.37 |
| mid | 81% | 1.64% | 0.99 | 0.34 |
| high | 7% | 0.14% | 0.09 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.109% | 5.3% | 2014 |
| GME@2004-01-02 | GME | 0.084% | 4.1% | 2285 |
| FOSL@2004-01-02 | FOSL | 0.074% | 3.6% | 2053 |
| SOLR@2008-07-24 |  | 0.064% | 3.1% | 506 |
| AXSM@2015-11-19 | AXSM | -0.063% | -3.1% | 695 |
| MGNX@2013-10-10 | MGNX | -0.058% | -2.8% | 1742 |
| STMP@2004-01-02 |  | 0.057% | 2.8% | 2475 |
| BLUE@2013-06-19 | BLUE | 0.050% | 2.5% | 1868 |
| CLVS@2011-11-16 | CLVS | 0.050% | 2.5% | 1913 |
| OVAS@2013-04-30 | OVAS | 0.049% | 2.4% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00317 | 281.1% | 0.8919% | 4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00353 | 199.7% | 0.7057% | 3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00277 | 145.0% | -0.4017% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00135 | 230.9% | -0.3127% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3127% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00181 | 140.1% | -0.2531% | -1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00345 | 70.5% | -0.2431% | -1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00271 | 85.3% | 0.2315% | 1.1% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00280 | -78.8% | 0.2203% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00162 | 134.8% | 0.2184% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 237% of the gross P&L (17% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.59% against -1.50%).
- Against the market: long side -1.11% a year (Sharpe -0.61), short side -0.39% (Sharpe -0.12; positive = its names lagged the market); long share 74%. Raw: long 6.76%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.43% | -0.26 | 0.37 |
| mid | 15% | -0.22% | -0.13 | 0.34 |
| high | 57% | -0.85% | -0.49 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.106% | -7.1% | 2012 |
| FOSL@2004-01-02 | FOSL | 0.072% | -4.8% | 2053 |
| MGNX@2013-10-10 | MGNX | -0.066% | 4.4% | 1742 |
| AMC@2013-12-18 | AMC | 0.064% | -4.3% | 1491 |
| TGI@2004-01-02 | TGI | -0.061% | 4.1% | 2517 |
| SOLR@2008-07-24 |  | 0.054% | -3.6% | 500 |
| OVAS@2013-04-30 | OVAS | 0.049% | -3.3% | 463 |
| BOOT@2014-10-30 | BOOT | 0.047% | -3.1% | 1471 |
| GLNG@2004-01-02 | GLNG | -0.047% | 3.1% | 2517 |
| FLDM@2011-02-10 | FLDM | 0.046% | -3.1% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00213 | 281.1% | 0.5993% | -4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00201 | 199.7% | 0.4024% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00240 | 146.0% | 0.3511% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00203 | 171.6% | -0.3476% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00189 | 151.2% | 0.2863% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00135 | 193.5% | 0.2613% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00177 | 145.0% | -0.2569% | 1.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00326 | 78.6% | 0.2562% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00183 | 130.4% | -0.2386% | 1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00204 | 109.7% | -0.2243% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.19 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **34,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
