# r2_pm64_dividend_month_premium__ctrl_post10

Control: the post-ex leg alone, -1 for the 10 sessions from the actual ex-date, payers balance.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.03 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 825% / 15% / 221% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0027 / -2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.59 |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.86 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 9.5% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.35 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.40 | -0.25 |
| residual Sharpe after momentum and reversal | 0.21 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.38 |
| rank IC x 100 | 0.17 | 0.21 |
| IC t-stat | 1.21 | 1.42 |
| P&L t-stat, gross, unsmoothed | -1.38 | -0.84 |
| Sharpe, gross, best-net half-life | 0.03 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.04 | **0.21** | -0.10 | 0.00 | 0.17 |
| unsmoothed (h0) | -0.40 | -0.40 | -0.04 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | -0.16 | 0.01 | -0.00 | -0.11 | -0.46 | 0.02 | -0.30 | -0.03 | 0.37 | 0.29 | 0.21 | 0.22 | -0.32 | 0.33 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.10 | -0.40 | -3.33% | 2.64% | 21.0% |
| 2 | -2.81 | -0.53 | -2.84% | 2.05% | 16.3% |
| 5 | -2.49 | -0.31 | -2.35% | 1.81% | 14.3% |
| 10 | -2.06 | -0.08 | -1.95% | 1.62% | 12.9% |
| 20 | -1.59 | 0.04 | -1.68% | 1.48% | 11.7% |
| 40 | -1.17 | 0.04 | -1.52% | 1.32% | 10.4% |
| 60 | -0.96 | 0.03 | -1.41% | 1.19% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.12 | 0.18 | 0.24 | 0.31 | 0.33 | 0.37 | 0.38 | 0.41 | 0.36 | 0.35 | 0.33 | 0.33 | 0.29 | 0.26 | 0.29 | 0.26 | 0.26 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.19 | -1.89 | 1.00 | -1.98 | -0.09 | -1.45 |
| 2013 | 0.35 | -0.76 | -2.88 | -0.89 | -4.02 | -0.65 | -2.00 |
| 2014 | 0.42 | -0.19 | -2.42 | -0.65 | -4.21 | 0.16 | -1.29 |
| 2015 | 0.47 | -1.04 | -2.86 | -0.38 | -3.26 | -1.05 | -2.27 |
| 2016 | 0.57 | 1.25 | -0.37 | 0.58 | -2.28 | 1.54 | 0.56 |
| 2017 | -0.24 | 1.15 | -0.86 | -1.33 | -4.54 | 0.68 | -0.58 |
| 2018 | -0.30 | -1.39 | -3.36 | -1.15 | -4.00 | -1.51 | -2.91 |
| 2019 | -0.34 | 1.34 | -0.70 | -0.49 | -3.25 | 1.21 | -0.06 |
| 2020 | -0.86 | -0.23 | -1.09 | -0.92 | -2.61 | -0.36 | -0.84 |
| 2021 | 1.11 | 0.23 | -1.38 | 0.34 | -2.50 | 0.20 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.04

- Top 1% of name-days: 825% of the gross P&L (15% of the absolute contributions); top 10 names: 221%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.03% against 0.04%).
- Against the market: long side 0.19% a year (Sharpe 0.09), short side -0.14% (Sharpe -0.08; positive = its names lagged the market); long share 340%. Raw: long 8.05%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 274% | 0.12% | 0.19 | 0.31 |
| mid | -777% | -0.35% | -0.52 | 0.31 |
| high | 603% | 0.27% | 0.44 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCX@2004-01-02 | FCX | 0.047% | 105.6% | 2497 |
| SIG@2004-11-16 | SIG | 0.045% | 101.4% | 2517 |
| AAON@2004-01-02 | AAON | 0.041% | 93.0% | 2517 |
| GME@2004-01-02 | GME | -0.039% | -87.3% | 2285 |
| TGI@2004-01-02 | TGI | 0.038% | 84.5% | 2517 |
| RCAP@2013-06-05 | RCAP | -0.035% | -79.3% | 252 |
| UFPI@2004-01-02 | UFPI | 0.033% | 74.7% | 2517 |
| THO@2004-01-02 | THO | -0.032% | -71.3% | 2517 |
| DVN@2004-01-02 | DVN | -0.031% | -70.7% | 2517 |
| CODI@2006-05-11 | CODI | 0.031% | 70.3% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00159 | 124.5% | 0.1982% | 44.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00197 | 75.0% | 0.1479% | 33.3% |  |
| 2020-04-09 | BANF@2004-01-05 | BANF | -0.01275 | 10.4% | -0.1328% | -29.9% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | 0.00270 | 49.3% | 0.1328% | 29.9% |  |
| 2020-03-09 | NBHC@2012-09-20 | NBHC | -0.00826 | -15.1% | 0.1250% | 28.1% |  |
| 2020-04-02 | BANF@2004-01-05 | BANF | -0.01261 | 9.6% | -0.1205% | -27.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00141 | 85.2% | 0.1199% | 27.0% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00267 | 43.1% | 0.1149% | 25.8% |  |
| 2020-04-06 | NHC@2004-01-02 | NHC | -0.01164 | 9.8% | -0.1146% | -25.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00149 | 76.6% | 0.1137% | 25.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 421% of the gross P&L (18% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.47% against -0.43%).
- Against the market: long side -0.34% a year (Sharpe -0.18), short side -0.09% (Sharpe -0.05; positive = its names lagged the market); long share 78%. Raw: long 7.53%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | 0.11% | 0.16 | 0.30 |
| mid | 91% | -0.39% | -0.60 | 0.31 |
| high | 35% | -0.15% | -0.22 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WST@2004-01-02 | WST | -0.059% | 13.6% | 2517 |
| NAT@2004-01-02 | NAT | 0.048% | -11.1% | 1427 |
| BCO@2004-01-02 | BCO | -0.045% | 10.5% | 2517 |
| WNR@2006-01-19 |  | -0.043% | 9.9% | 1384 |
| KALU@2006-07-07 | KALU | -0.042% | 9.8% | 2517 |
| QSC@2004-01-02 |  | -0.041% | 9.5% | 670 |
| X@2004-01-02 | X | 0.041% | -9.4% | 2517 |
| VRTS@2009-01-02 | VRTS | -0.040% | 9.2% | 2266 |
| MORN@2005-05-03 | MORN | -0.039% | 8.9% | 2517 |
| PNC@2004-01-02 | PNC | -0.037% | 8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00385 | 65.8% | -0.2534% | 5.9% |  |
| 2019-04-25 | CNSL@2005-07-22 | CNSL | -0.00587 | -34.2% | 0.2007% | -4.7% |  |
| 2020-07-29 | BCO@2004-01-02 | BCO | -0.00636 | 25.5% | -0.1625% | 3.8% |  |
| 2013-05-06 | ABFS@2004-01-02 | ABFS | -0.00404 | 39.6% | -0.1602% | 3.7% |  |
| 2021-12-30 | VGR@2004-01-02 | VGR | 0.00416 | -34.1% | -0.1420% | 3.3% |  |
| 2018-10-19 | OZRK@2004-01-02 | OZK | -0.00523 | -26.8% | 0.1400% | -3.2% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | -0.00295 | 47.3% | -0.1394% | 3.2% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | -0.00362 | 38.4% | -0.1388% | 3.2% |  |
| 2013-07-31 | QSC@2004-01-02 | QCOR | -0.00486 | 28.4% | -0.1381% | 3.2% |  |
| 2018-10-31 | SSW@2005-08-09 | SSW | -0.00601 | 22.0% | -0.1320% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | -0.02 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **58,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
