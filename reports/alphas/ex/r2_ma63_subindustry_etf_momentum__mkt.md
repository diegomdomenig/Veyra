# r2_ma63_subindustry_etf_momentum__mkt

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: the main neutralised to market and style instead of industry (keeps the SIC2 mean of the score).

Family MA, catalogue idea MA63; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 12% / 43% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.00 | -0.20 |
| residual Sharpe after momentum and reversal | 0.04 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | -0.05 |
| rank IC x 100 | 0.23 | 0.25 |
| IC t-stat | 1.44 | 1.27 |
| P&L t-stat, gross, unsmoothed | -0.00 | -0.64 |
| Sharpe, gross, best-net half-life | 0.30 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.04** | 0.33 | -0.02 | 0.40 |
| unsmoothed (h0) | -0.00 | -0.05 | 0.21 | -0.14 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.09 | 0.02 | -0.00 | -0.02 | 0.53 | 0.04 | 0.15 | 0.14 | -0.27 | -0.23 | -0.28 | -0.18 | 0.17 | 0.36 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.00 | -1.88% | 1.63% | 12.9% |
| 2 | -0.37 | 0.01 | -1.04% | 0.81% | 6.4% |
| 5 | -0.27 | 0.03 | -0.76% | 0.59% | 4.7% |
| 10 | -0.21 | 0.05 | -0.60% | 0.48% | 3.8% |
| 20 | -0.10 | 0.12 | -0.29% | 0.39% | 3.1% |
| 40 | 0.04 | 0.24 | 0.10% | 0.34% | 2.7% |
| 60 | 0.11 | 0.30 | 0.33% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.21 | 0.24 | 0.25 | 0.23 | 0.25 | 0.27 | 0.28 | 0.24 | 0.25 | 0.32 | 0.30 | 0.27 | 0.27 | 0.27 | 0.23 | 0.27 | 0.31 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.65 | 0.38 | -0.39 | -1.28 | 0.65 | 0.38 |
| 2013 | -0.03 | 1.81 | 1.46 | -0.07 | -1.22 | 1.81 | 1.46 |
| 2014 | 0.27 | 0.16 | -0.11 | 0.67 | -0.66 | 0.16 | -0.11 |
| 2015 | 1.53 | 1.65 | 1.46 | 2.12 | 1.42 | 1.65 | 1.46 |
| 2016 | -0.03 | -0.33 | -0.51 | -0.44 | -1.19 | -0.33 | -0.51 |
| 2017 | 0.17 | -0.14 | -0.34 | -0.10 | -0.80 | -0.14 | -0.34 |
| 2018 | 0.89 | 1.28 | 1.10 | 0.94 | 0.25 | 1.28 | 1.10 |
| 2019 | -0.67 | -1.10 | -1.27 | -1.38 | -1.97 | -1.10 | -1.27 |
| 2020 | 0.21 | 0.02 | -0.13 | -0.39 | -0.81 | 0.02 | -0.13 |
| 2021 | -0.05 | 0.18 | -0.03 | -0.27 | -0.79 | 0.18 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: -41% of the gross P&L (12% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.86% against 0.89%).
- Against the market: long side 0.91% a year (Sharpe 0.59), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 8.78%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.28% | 0.26 | 0.31 |
| mid | 20% | 0.18% | 0.15 | 0.33 |
| high | 48% | 0.43% | 0.30 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.073% | 8.2% | 1173 |
| CDE@2004-01-02 | CDE | 0.043% | 4.8% | 1968 |
| TSLA@2010-06-29 | TSLA | 0.039% | 4.3% | 2328 |
| ADPT@2014-06-25 | ADPT | 0.037% | 4.1% | 124 |
| FCX@2004-01-02 | FCX | 0.035% | 3.9% | 2497 |
| GME@2004-01-02 | GME | 0.034% | 3.8% | 2285 |
| WLT@2004-01-02 | WLT | 0.031% | 3.5% | 670 |
| CGNX@2004-01-02 | CGNX | 0.031% | 3.5% | 2517 |
| ARIA@2004-01-02 |  | 0.030% | 3.4% | 1173 |
| ADNT@2016-10-31 | ADNT | 0.030% | 3.3% | 732 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00200 | 95.2% | 0.1908% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00125 | 146.0% | 0.1819% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1443% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1360% | 1.5% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00243 | 53.7% | 0.1303% | 1.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00174 | 73.1% | -0.1273% | -1.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00185 | -68.0% | 0.1260% | 1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00093 | 114.4% | -0.1066% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00097 | 108.0% | 0.1053% | 1.2% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00174 | 59.1% | -0.1031% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 3077% of the gross P&L (11% of the absolute contributions); top 10 names: -250%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.08% against -0.00%).
- Against the market: long side 0.28% a year (Sharpe 0.18), short side -0.29% (Sharpe -0.16; positive = its names lagged the market); long share -3749%. Raw: long 8.15%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3208% | -0.06% | -0.06 | 0.31 |
| mid | -4603% | 0.08% | 0.07 | 0.33 |
| high | 1495% | -0.03% | -0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.046% | -2570.6% | 1173 |
| GME@2004-01-02 | GME | -0.040% | 2243.2% | 2285 |
| BAS@2005-12-09 | BAS | -0.033% | 1871.1% | 1383 |
| TSLA@2010-06-29 | TSLA | 0.031% | -1737.9% | 2328 |
| AMHC@2004-01-02 | TVTY | -0.031% | 1729.6% | 2517 |
| ESI@2004-01-02 | ESI | 0.031% | -1716.3% | 691 |
| STRP@2013-08-01 |  | 0.029% | -1599.3% | 248 |
| LEAF@2013-10-16 | OMF | -0.028% | 1568.0% | 1467 |
| CRC@2014-12-01 | CRC | 0.028% | -1544.8% | 626 |
| HOME@2016-08-04 |  | -0.027% | 1507.3% | 352 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2002% | 1124.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1870% | -1050.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00123 | 151.2% | 0.1864% | -1046.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00149 | 92.7% | -0.1383% | 776.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00114 | 114.4% | 0.1305% | -732.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00133 | 87.7% | 0.1164% | -653.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00058 | 193.5% | -0.1113% | 625.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00090 | 112.2% | 0.1005% | -564.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00089 | 112.4% | -0.0998% | 560.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00104 | 95.2% | 0.0988% | -554.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.27 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **84,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
