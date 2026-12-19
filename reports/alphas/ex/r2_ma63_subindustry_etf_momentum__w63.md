# r2_ma63_subindustry_etf_momentum__w63

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: spread sums over 63 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.54 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 178% / 12% / -25% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.55 | -0.39 |
| residual Sharpe after momentum and reversal | -0.54 | -0.50 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.29 |
| rank IC x 100 | -0.09 | -0.01 |
| IC t-stat | -0.87 | -0.04 |
| P&L t-stat, gross, unsmoothed | -1.75 | -1.23 |
| Sharpe, gross, best-net half-life | -0.12 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.54** | 0.36 | -0.03 | 0.55 |
| unsmoothed (h0) | -0.55 | -0.62 | 0.20 | -0.13 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.04 | -0.03 | 0.01 | -0.08 | 0.65 | 0.04 | 0.12 | 0.21 | -0.25 | -0.26 | -0.20 | -0.15 | 0.14 | 0.51 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | -0.55 | -4.08% | 2.72% | 21.6% |
| 2 | -1.19 | -0.47 | -2.40% | 1.21% | 9.6% |
| 5 | -0.98 | -0.46 | -2.02% | 0.82% | 6.5% |
| 10 | -0.86 | -0.44 | -1.81% | 0.63% | 5.0% |
| 20 | -0.71 | -0.36 | -1.53% | 0.50% | 4.0% |
| 40 | -0.52 | -0.22 | -1.16% | 0.41% | 3.2% |
| 60 | -0.40 | -0.12 | -0.89% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.08 | -0.06 | -0.03 | -0.04 | -0.03 | -0.00 | -0.00 | -0.01 | -0.04 | -0.04 | -0.04 | -0.02 | 0.02 | 0.02 | -0.01 | -0.04 | -0.03 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.89 | -1.22 | -0.82 | -2.77 | -0.89 | -1.22 |
| 2013 | -0.46 | 0.07 | -0.43 | -2.56 | -5.29 | 0.07 | -0.43 |
| 2014 | 0.04 | -0.67 | -1.15 | 0.03 | -2.29 | -0.67 | -1.15 |
| 2015 | 0.55 | 1.20 | 0.95 | 0.95 | -0.38 | 1.20 | 0.95 |
| 2016 | -0.15 | -1.66 | -1.96 | -0.52 | -2.32 | -1.66 | -1.96 |
| 2017 | -0.01 | 0.08 | -0.27 | -0.24 | -2.02 | 0.08 | -0.27 |
| 2018 | -0.15 | 0.90 | 0.61 | -0.99 | -2.71 | 0.90 | 0.61 |
| 2019 | -0.45 | -1.04 | -1.33 | -1.30 | -2.93 | -1.04 | -1.33 |
| 2020 | 0.22 | -0.10 | -0.29 | -0.90 | -1.76 | -0.10 | -0.29 |
| 2021 | -0.19 | 0.29 | 0.03 | -0.36 | -1.49 | 0.29 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: 178% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.30% against -0.27%).
- Against the market: long side 0.33% a year (Sharpe 0.26), short side -0.62% (Sharpe -0.40; positive = its names lagged the market); long share -118%. Raw: long 8.21%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.03% | -0.03 | 0.29 |
| mid | 99% | -0.27% | -0.27 | 0.32 |
| high | -10% | 0.03% | 0.02 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.055% | -20.2% | 248 |
| GME@2004-01-02 | GME | -0.045% | 16.4% | 2285 |
| AIR@2004-01-02 | AIR | -0.035% | 12.8% | 2517 |
| RRC@2004-01-02 | RRC | 0.033% | -11.9% | 2330 |
| CGNX@2004-01-02 | CGNX | 0.030% | -10.8% | 2517 |
| ACHN@2006-10-26 |  | 0.029% | -10.6% | 881 |
| XHR@2015-02-04 | XHR | -0.028% | 10.2% | 1173 |
| TSLA@2010-06-29 | TSLA | 0.028% | -10.1% | 2328 |
| UPL@2004-01-02 | UPL | 0.027% | -9.9% | 985 |
| PTEN@2004-01-02 | PTEN | -0.027% | 9.7% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00225 | 151.2% | 0.3408% | -12.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00178 | 83.0% | -0.1480% | 5.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00122 | 112.2% | 0.1372% | -5.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00108 | 124.5% | 0.1348% | -4.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00174 | 72.9% | 0.1265% | -4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00085 | 134.8% | -0.1149% | 4.2% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00192 | 57.1% | 0.1095% | -4.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00127 | 84.2% | -0.1068% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00058 | 171.6% | -0.0994% | 3.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00140 | -69.2% | -0.0969% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.13% against -1.11%).
- Against the market: long side -0.39% a year (Sharpe -0.28), short side -0.72% (Sharpe -0.51; positive = its names lagged the market); long share 35%. Raw: long 7.48%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.39% | -0.44 | 0.29 |
| mid | 27% | -0.30% | -0.34 | 0.32 |
| high | 37% | -0.41% | -0.33 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | -0.029% | 2.7% | 2517 |
| STRP@2013-08-01 |  | 0.028% | -2.6% | 248 |
| CIR@2004-01-02 | CIR | -0.028% | 2.6% | 2454 |
| X@2004-01-02 | X | 0.027% | -2.5% | 2517 |
| BHI@2004-01-02 | BKR | -0.027% | 2.5% | 2517 |
| BAS@2005-12-09 | BAS | -0.027% | 2.5% | 1383 |
| SPN@2004-01-02 | SPN | -0.026% | 2.3% | 1761 |
| SOLR@2008-07-24 |  | 0.025% | -2.2% | 506 |
| ATW@2004-01-02 |  | -0.025% | 2.2% | 1469 |
| APC@2004-01-02 |  | 0.024% | -2.2% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00128 | 151.2% | 0.1933% | -1.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00150 | 91.1% | 0.1363% | -1.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00163 | 83.0% | -0.1356% | 1.2% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.00359 | -33.4% | 0.1202% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00120 | 97.6% | 0.1175% | -1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00084 | 124.5% | -0.1050% | 0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00103 | -92.8% | 0.0956% | -0.9% | yes |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00177 | 52.7% | 0.0933% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00054 | 171.6% | -0.0930% | 0.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00098 | 92.6% | -0.0911% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **84,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
