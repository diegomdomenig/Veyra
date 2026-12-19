# r2_ma63_subindustry_etf_momentum__oos_ind1_w63

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_ind1, spread sums over 63 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 12% / 35% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.13 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.13 |
| residual Sharpe after momentum and reversal | -0.06 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.12 |
| rank IC x 100 | 0.03 | 0.15 |
| IC t-stat | 0.31 | 1.11 |
| P&L t-stat, gross, unsmoothed | 0.11 | 0.40 |
| Sharpe, gross, best-net half-life | 0.08 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **-0.06** | 0.17 | -0.02 | 0.22 |
| unsmoothed (h0) | 0.03 | 0.08 | 0.11 | -0.09 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.01 | -0.03 | 0.02 | -0.08 | 0.40 | 0.04 | 0.04 | 0.17 | -0.13 | -0.16 | -0.13 | -0.08 | 0.05 | 0.21 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.03 | -2.80% | 2.60% | 20.6% |
| 2 | -0.82 | -0.02 | -1.42% | 1.14% | 9.0% |
| 5 | -0.69 | -0.09 | -1.18% | 0.77% | 6.1% |
| 10 | -0.61 | -0.12 | -1.05% | 0.60% | 4.8% |
| 20 | -0.49 | -0.07 | -0.85% | 0.48% | 3.8% |
| 40 | -0.37 | 0.02 | -0.62% | 0.40% | 3.1% |
| 60 | -0.29 | 0.08 | -0.47% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | 0.00 | 0.00 | -0.01 | 0.02 | 0.02 | 0.01 | 0.00 | -0.01 | -0.03 | -0.05 | -0.05 | -0.04 | -0.03 | -0.07 | -0.07 | -0.07 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | -0.74 | -1.16 | -1.42 | -3.53 | -0.74 | -1.16 |
| 2013 | -0.13 | 0.11 | -0.43 | -0.71 | -3.40 | 0.11 | -0.43 |
| 2014 | 0.21 | -0.96 | -1.52 | 0.10 | -2.64 | -0.96 | -1.52 |
| 2015 | 0.57 | 1.97 | 1.64 | 1.47 | -0.36 | 1.97 | 1.64 |
| 2016 | -0.17 | -1.23 | -1.61 | 0.17 | -1.61 | -1.23 | -1.61 |
| 2017 | 0.11 | 0.55 | 0.08 | 0.36 | -1.71 | 0.55 | 0.08 |
| 2018 | -0.11 | 0.45 | 0.01 | -0.46 | -2.65 | 0.45 | 0.01 |
| 2019 | -0.04 | -0.60 | -1.04 | 0.05 | -1.84 | -0.60 | -1.04 |
| 2020 | 0.05 | 0.06 | -0.21 | -0.34 | -1.21 | 0.06 | -0.21 |
| 2021 | 0.16 | 0.55 | 0.24 | 0.69 | -0.54 | 0.55 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: -117% of the gross P&L (12% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.10% against 0.14%).
- Against the market: long side 0.55% a year (Sharpe 0.44), short side -0.43% (Sharpe -0.32; positive = its names lagged the market); long share 459%. Raw: long 8.42%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 229% | 0.31% | 0.36 | 0.29 |
| mid | -142% | -0.19% | -0.23 | 0.32 |
| high | 12% | 0.02% | 0.02 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JAZZ@2007-06-01 | JAZZ | -0.033% | -24.8% | 2475 |
| PTEN@2004-01-02 | PTEN | -0.030% | -22.0% | 2096 |
| OLN@2004-01-02 | OLN | 0.029% | 21.8% | 2517 |
| JOYG@2004-01-02 |  | 0.029% | 21.4% | 1340 |
| EXXI@2007-08-01 | EXXI | 0.026% | 19.4% | 733 |
| WRLD@2004-01-02 | WRLD | 0.026% | 18.9% | 2517 |
| NAV@2004-01-02 |  | 0.025% | 18.4% | 2411 |
| ASPS@2009-08-10 | ASPS | -0.024% | -17.8% | 1846 |
| HAL@2004-01-02 | HAL | -0.024% | -17.8% | 2517 |
| CAP@2007-05-16 |  | 0.024% | 17.8% | 648 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00129 | 112.2% | 0.1446% | 10.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00077 | 172.2% | 0.1323% | 9.8% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00267 | 47.9% | 0.1278% | 9.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00260 | -44.4% | 0.1155% | 8.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1102% | 8.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00088 | 121.7% | 0.1066% | 7.9% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00156 | -60.9% | 0.0948% | 7.0% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00170 | -54.9% | 0.0932% | 6.9% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00213 | 43.1% | 0.0915% | 6.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00083 | 106.0% | 0.0882% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: -211%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.06%).
- Against the market: long side 0.47% a year (Sharpe 0.35), short side -0.42% (Sharpe -0.31; positive = its names lagged the market); long share 892%. Raw: long 8.34%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 258% | 0.15% | 0.17 | 0.29 |
| mid | -467% | -0.26% | -0.29 | 0.32 |
| high | 309% | 0.17% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.038% | -67.8% | 2517 |
| HAL@2004-01-02 | HAL | -0.032% | -57.1% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.032% | -57.1% | 2096 |
| GME@2004-01-02 | GME | 0.031% | 54.3% | 2285 |
| X@2004-01-02 | X | 0.030% | 53.2% | 2517 |
| BHI@2004-01-02 | BKR | -0.027% | -47.8% | 2517 |
| CF@2005-08-11 | CF | -0.026% | -46.2% | 2517 |
| CNS@2004-08-13 | CNS | 0.026% | 45.6% | 2517 |
| SPN@2004-01-02 | SPN | -0.025% | -44.1% | 1761 |
| OIS@2004-01-02 | OIS | -0.025% | -43.7% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00126 | -89.9% | 0.1134% | 20.1% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00114 | 97.6% | 0.1113% | 19.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00199 | 55.4% | -0.1102% | -19.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00114 | 96.0% | 0.1095% | 19.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00062 | 172.2% | 0.1064% | 18.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00091 | 106.0% | 0.0966% | 17.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00077 | 121.7% | 0.0933% | 16.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00045 | 193.5% | -0.0877% | -15.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00166 | -51.9% | 0.0862% | 15.3% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.00162 | 52.6% | -0.0852% | -15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.05 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **86,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
