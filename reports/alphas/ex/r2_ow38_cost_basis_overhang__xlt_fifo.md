# r2_ow38_cost_basis_overhang__xlt_fifo

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt with FIFO cost.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.35 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.40 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 17% / 11% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.59 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.01 |
| Sharpe, net, traded one session later | 1.03 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.69% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 1.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.01 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 1.20 | 0.97 |
| residual Sharpe after momentum and reversal | 1.35 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 1.40 | 1.06 |
| rank IC x 100 | 0.18 | 0.38 |
| IC t-stat | 2.59 | 4.18 |
| P&L t-stat, gross, unsmoothed | 3.47 | 2.74 |
| Sharpe, gross, best-net half-life | 1.36 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.01 | 0.76 |
| best-net half-life | 20 | 20 |
| style R² | 0.18 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.36 | **1.35** | 0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 1.20 | 1.04 | 0.06 | 0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.14 | 0.09 | -0.05 | -0.26 | 0.13 | 0.04 | 0.02 | 0.17 | -0.22 | -0.11 | -0.00 | -0.03 | -0.02 | 0.18 | 1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 1.20 | 0.68% | 1.22% | 9.7% |
| 2 | 0.76 | 1.25 | 1.33% | 0.61% | 4.9% |
| 5 | 0.88 | 1.29 | 1.51% | 0.46% | 3.6% |
| 10 | 0.96 | 1.34 | 1.63% | 0.39% | 3.1% |
| 20 | 1.01 | 1.36 | 1.69% | 0.34% | 2.7% |
| 40 | 1.00 | 1.34 | 1.63% | 0.31% | 2.5% |
| 60 | 0.97 | 1.32 | 1.57% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.20 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.22 | 0.23 | 0.23 | 0.24 | 0.22 | 0.22 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.38 | -0.01 | 0.28 | -0.60 | 0.38 | -0.01 |
| 2013 | 0.10 | 1.11 | 0.69 | 0.63 | -0.41 | 1.11 | 0.69 |
| 2014 | 0.50 | 3.21 | 2.78 | 3.12 | 2.03 | 3.21 | 2.78 |
| 2015 | 0.03 | 0.64 | 0.23 | -0.07 | -1.06 | 0.64 | 0.23 |
| 2016 | -0.08 | 2.46 | 2.11 | 2.58 | 1.70 | 2.46 | 2.11 |
| 2017 | -0.21 | 0.54 | 0.17 | -0.22 | -1.13 | 0.54 | 0.17 |
| 2018 | 0.08 | 0.52 | 0.13 | 0.25 | -0.66 | 0.52 | 0.13 |
| 2019 | 0.23 | 0.80 | 0.45 | 0.94 | 0.01 | 0.80 | 0.45 |
| 2020 | 0.56 | 1.57 | 1.25 | 2.48 | 1.83 | 1.57 | 1.25 |
| 2021 | 0.53 | 2.20 | 1.93 | 1.30 | 0.76 | 2.20 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.36

- Top 1% of name-days: 27% of the gross P&L (17% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 2.24% against 2.28%).
- Against the market: long side 1.12% a year (Sharpe 0.78), short side 1.17% (Sharpe 0.64; positive = its names lagged the market); long share 49%. Raw: long 8.98%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.79% | 0.71 | 0.36 |
| mid | 39% | 0.88% | 0.85 | 0.33 |
| high | 27% | 0.60% | 0.60 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.075% | 3.3% | 2285 |
| ENDP@2004-01-02 | ENDP | 0.070% | 3.1% | 1948 |
| ENPH@2012-03-30 | ENPH | -0.066% | -2.9% | 862 |
| SM@2004-01-02 | SM | 0.063% | 2.8% | 2307 |
| CWEI@2004-01-02 |  | 0.060% | 2.7% | 1340 |
| SPWRA@2008-09-30 | SPWR | 0.057% | 2.5% | 2331 |
| BLUE@2013-06-19 | BLUE | -0.057% | -2.5% | 1394 |
| SDRL@2010-04-15 | SDRL | -0.054% | -2.4% | 828 |
| SVU@2004-01-02 |  | 0.054% | 2.4% | 1220 |
| OLG@2004-01-02 | BRS | 0.053% | 2.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00283 | 199.7% | 0.5651% | 2.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00275 | 108.0% | 0.2972% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00158 | 168.1% | -0.2655% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00215 | 112.2% | 0.2409% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00163 | 146.0% | 0.2377% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2194% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00224 | 96.0% | -0.2152% | -0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00235 | 87.7% | 0.2058% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00158 | 130.0% | 0.2056% | 0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00190 | 95.9% | 0.1822% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.20

- Top 1% of name-days: 29% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.07% against 2.15%).
- Against the market: long side 1.36% a year (Sharpe 0.77), short side 0.80% (Sharpe 0.39; positive = its names lagged the market); long share 63%. Raw: long 9.24%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.79% | 0.67 | 0.36 |
| mid | 40% | 0.87% | 0.75 | 0.33 |
| high | 23% | 0.50% | 0.45 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.090% | 4.2% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.066% | -3.1% | 862 |
| SVU@2004-01-02 |  | 0.062% | 2.9% | 1213 |
| ENDP@2004-01-02 | ENDP | 0.058% | 2.7% | 1948 |
| SPWRA@2008-09-30 | SPWR | 0.058% | 2.7% | 2331 |
| PLCE@2004-01-02 | PLCE | 0.056% | 2.6% | 2517 |
| WLT@2004-01-02 | WLT | -0.055% | -2.6% | 670 |
| BLUE@2013-06-19 | BLUE | -0.055% | -2.5% | 1394 |
| WATT@2014-03-28 | WATT | -0.054% | -2.5% | 547 |
| SAGE@2014-07-18 | SAGE | 0.054% | 2.5% | 1118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00267 | 199.7% | 0.5337% | 2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00190 | 168.1% | -0.3191% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00213 | 146.0% | 0.3114% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00232 | 130.0% | 0.3011% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00177 | 145.0% | -0.2572% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00229 | 112.2% | 0.2564% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00234 | 108.0% | 0.2529% | 1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00260 | 96.0% | -0.2498% | -1.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00267 | 73.9% | 0.1971% | 0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00222 | 87.7% | 0.1946% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.09 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **36,080**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
