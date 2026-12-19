# r2_fc32_cash_confirmation__xint

The pure interaction: |e| c residualised each session on e and c over names whose 10-Q became usable in the last 63 sessions; held 60 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 13% / 9% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -3.09 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.12 |
| residual Sharpe after momentum and reversal | 0.38 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.25 |
| rank IC x 100 | -0.12 | -0.13 |
| IC t-stat | -3.09 | -3.17 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.39 |
| Sharpe, gross, best-net half-life | 0.30 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.38** | -0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.07 | 0.05 | -0.04 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.00 | -0.03 | -0.02 | -0.03 | -0.09 | 0.03 | -0.04 | -0.06 | 0.12 | 0.09 | 0.04 | 0.05 | -0.09 | 0.03 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -0.07 | -1.39% | 1.06% | 8.4% |
| 2 | -0.93 | -0.02 | -1.00% | 0.73% | 5.8% |
| 5 | -0.72 | 0.06 | -0.76% | 0.58% | 4.6% |
| 10 | -0.55 | 0.15 | -0.58% | 0.49% | 3.9% |
| 20 | -0.40 | 0.23 | -0.44% | 0.43% | 3.4% |
| 40 | -0.30 | 0.29 | -0.32% | 0.38% | 3.0% |
| 60 | -0.25 | 0.30 | -0.27% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.12 | -0.10 | -0.09 | -0.09 | -0.09 | -0.11 | -0.10 | -0.09 | -0.09 | -0.07 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.09 | -0.56 | 1.09 | 0.06 | -0.09 | -0.56 |
| 2013 | -0.23 | 1.06 | 0.43 | -1.05 | -2.49 | 1.06 | 0.43 |
| 2014 | -0.20 | -0.89 | -1.53 | -0.95 | -2.39 | -0.89 | -1.53 |
| 2015 | -0.31 | -0.46 | -1.04 | -0.43 | -1.73 | -0.46 | -1.04 |
| 2016 | -0.35 | 0.94 | 0.36 | -0.80 | -2.14 | 0.94 | 0.36 |
| 2017 | -0.16 | 0.27 | -0.32 | -0.44 | -1.91 | 0.27 | -0.32 |
| 2018 | -0.00 | 0.09 | -0.49 | 0.21 | -1.10 | 0.09 | -0.49 |
| 2019 | -0.07 | -0.19 | -0.73 | -0.01 | -1.32 | -0.19 | -0.73 |
| 2020 | 0.17 | 1.35 | 0.86 | 1.44 | 0.58 | 1.35 | 0.86 |
| 2021 | -0.21 | 0.55 | 0.03 | -1.25 | -2.34 | 0.55 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 82% of the gross P&L (13% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.26% against 0.33%).
- Against the market: long side 0.24% a year (Sharpe 0.27), short side 0.10% (Sharpe 0.11; positive = its names lagged the market); long share 70%. Raw: long 8.11%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | 0.44% | 0.63 | 0.30 |
| mid | -73% | -0.24% | -0.32 | 0.32 |
| high | 41% | 0.14% | 0.19 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAPL@2004-01-02 | AAPL | 0.057% | 17.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.043% | 13.0% | 973 |
| OMI@2004-01-02 | OMI | -0.042% | -12.6% | 2218 |
| EDMC@2009-10-02 | EDMC | 0.041% | 12.4% | 109 |
| GME@2004-01-02 | GME | 0.040% | 12.1% | 2285 |
| GPS@2004-01-02 | GPS | -0.039% | -11.8% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.039% | -11.7% | 1586 |
| ARWR@2004-09-03 | ARWR | 0.038% | 11.5% | 1429 |
| NFLX@2004-01-02 | NFLX | -0.035% | -10.6% | 2517 |
| DDS@2004-01-02 | DDS | -0.035% | -10.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00211 | 87.3% | -0.1838% | -5.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00096 | 170.8% | 0.1640% | 4.9% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | 0.00522 | -29.8% | -0.1556% | -4.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00137 | 112.4% | 0.1535% | 4.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00175 | -84.5% | 0.1482% | 4.5% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00124 | 114.4% | -0.1414% | -4.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00138 | 101.1% | -0.1393% | -4.2% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00616 | 20.9% | 0.1291% | 3.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00137 | -89.9% | -0.1232% | -3.7% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00118 | 103.9% | -0.1230% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -98% of the gross P&L (12% of the absolute contributions); top 10 names: -128%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.12% against -0.08%).
- Against the market: long side 0.10% a year (Sharpe 0.10), short side -0.17% (Sharpe -0.17; positive = its names lagged the market); long share -136%. Raw: long 7.96%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | -0.16% | -0.21 | 0.29 |
| mid | 259% | -0.21% | -0.31 | 0.32 |
| high | -349% | 0.29% | 0.42 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.062% | -75.7% | 106 |
| GME@2004-01-02 | GME | 0.051% | -62.4% | 1858 |
| MW@2004-01-02 | TLRD | -0.044% | 53.1% | 1780 |
| AAPL@2004-01-02 | AAPL | 0.041% | -50.1% | 2391 |
| DDS@2004-01-02 | DDS | -0.040% | 48.7% | 2284 |
| CSC@2004-01-02 |  | -0.038% | 46.5% | 994 |
| MYGN@2004-01-02 | MYGN | 0.036% | -44.1% | 2156 |
| APA@2004-01-02 | APA | 0.036% | -43.6% | 2103 |
| CRM@2004-06-23 | CRM | 0.035% | -42.6% | 2348 |
| TSRO@2012-06-28 |  | -0.035% | 42.2% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00183 | 114.4% | -0.2093% | 25.5% |  |
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01104 | 18.5% | -0.2046% | 25.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00132 | 146.0% | -0.1930% | 23.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1794% | 21.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00172 | 103.9% | 0.1784% | -21.8% |  |
| 2018-02-09 | WAIR@2011-07-28 | WAIR | 0.00505 | 27.5% | 0.1387% | -16.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1371% | 16.7% |  |
| 2012-02-22 | CHS@2004-01-02 | CHS | 0.00807 | 16.6% | 0.1342% | -16.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1328% | 16.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1321% | 16.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.21 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **78,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
