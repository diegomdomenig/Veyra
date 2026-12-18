# r2_pm7_tug_resid_z__on_small

Overnight leg alone, less liquid half only (catalogue: stronger there).

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.00 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.52 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 13% / 11% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.29 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.00 |
| residual Sharpe after momentum and reversal | 1.00 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.33 |
| rank IC x 100 | -0.09 | -0.09 |
| IC t-stat | -1.28 | -1.13 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.00 |
| Sharpe, gross, best-net half-life | 0.50 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.10 |
| best-net half-life | 40 | 60 |
| style R² | 0.45 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.50 | **1.00** | -0.30 | -0.04 | 0.39 |
| unsmoothed (h0) | 0.23 | 0.73 | -0.34 | -0.04 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.11 | -0.27 | -0.00 | 0.03 | -0.19 | -0.59 | 0.09 | -0.34 | -0.01 | 0.24 | 0.29 | 0.25 | 0.25 | -0.30 | 0.45 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.23 | -0.54% | 0.82% | 6.5% |
| 2 | -0.06 | 0.27 | -0.13% | 0.50% | 4.0% |
| 5 | 0.01 | 0.31 | 0.03% | 0.41% | 3.3% |
| 10 | 0.09 | 0.36 | 0.20% | 0.37% | 2.9% |
| 20 | 0.18 | 0.44 | 0.39% | 0.33% | 2.6% |
| 40 | 0.25 | 0.50 | 0.54% | 0.31% | 2.5% |
| 60 | 0.24 | 0.49 | 0.53% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.08 | -0.09 | -0.08 | -0.07 | -0.07 | -0.08 | -0.06 | -0.06 | -0.05 | -0.06 | -0.06 | -0.06 | -0.04 | -0.04 | -0.03 | -0.03 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.85 | 1.51 | 0.97 | 0.35 | 1.85 | 1.51 |
| 2013 | -0.08 | 1.01 | 0.66 | 0.50 | -0.16 | 1.01 | 0.66 |
| 2014 | 0.08 | 1.01 | 0.65 | 0.45 | -0.19 | 1.01 | 0.65 |
| 2015 | -0.56 | -1.20 | -1.40 | -1.15 | -1.50 | -1.20 | -1.40 |
| 2016 | 0.24 | 3.04 | 2.82 | 3.00 | 2.58 | 3.04 | 2.82 |
| 2017 | -0.33 | -0.05 | -0.37 | -0.05 | -0.67 | -0.05 | -0.37 |
| 2018 | 0.29 | 2.61 | 2.29 | 1.46 | 0.86 | 2.61 | 2.29 |
| 2019 | 0.12 | 0.28 | -0.03 | 0.99 | 0.46 | 0.28 | -0.03 |
| 2020 | -0.35 | -0.71 | -0.91 | -1.13 | -1.45 | -0.71 | -0.91 |
| 2021 | -0.40 | -0.73 | -0.99 | -0.89 | -1.40 | -0.73 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.50

- Top 1% of name-days: 129% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.11% against 1.10%).
- Against the market: long side 0.51% a year (Sharpe 0.25), short side 0.59% (Sharpe 0.33; positive = its names lagged the market); long share 46%. Raw: long 8.38%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.34% | 0.83 | 0.66 |
| mid | -19% | -0.21% | -0.18 | 0.33 |
| high | -3% | -0.03% | -0.33 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.063% | 5.7% | 2517 |
| PVAC@2016-12-28 | PVAC | 0.049% | 4.4% | 439 |
| GSM@2009-07-30 | GSM | 0.048% | 4.3% | 1742 |
| OMI@2004-01-02 | OMI | -0.046% | -4.2% | 2366 |
| NEOG@2004-01-02 | NEOG | 0.046% | 4.2% | 2517 |
| XON@2013-08-08 |  | -0.046% | -4.1% | 1342 |
| MTW@2004-01-02 | MTW | 0.044% | 4.0% | 1339 |
| AVM@2004-01-02 |  | 0.043% | 4.0% | 2244 |
| LORL@2005-12-08 | LORL | -0.042% | -3.8% | 2390 |
| NTLA@2016-05-06 | NTLA | -0.041% | -3.7% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00201 | 171.6% | -0.3442% | -3.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00227 | 146.0% | -0.3318% | -3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00175 | 130.0% | 0.2273% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00192 | 112.4% | 0.2162% | 2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00219 | 91.1% | -0.1993% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00110 | 168.1% | -0.1841% | -1.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00171 | 103.9% | -0.1774% | -1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00217 | -81.2% | 0.1759% | 1.6% | yes |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00249 | -61.9% | -0.1540% | -1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00181 | -82.8% | -0.1497% | -1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 203% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.52% against 0.53%).
- Against the market: long side 0.46% a year (Sharpe 0.21), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 88%. Raw: long 8.33%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 188% | 1.00% | 0.61 | 0.67 |
| mid | -88% | -0.47% | -0.39 | 0.33 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGH@2007-10-10 | TGH | 0.060% | 11.2% | 2517 |
| LORL@2005-12-08 | LORL | -0.047% | -8.9% | 2390 |
| OMI@2004-01-02 | OMI | -0.046% | -8.7% | 2144 |
| PVAC@2016-12-28 | PVAC | 0.045% | 8.5% | 439 |
| BCEI@2011-12-15 |  | -0.044% | -8.2% | 1112 |
| DW@2004-01-02 | LCII | 0.043% | 8.1% | 2517 |
| BOFI@2005-03-15 | AX | -0.042% | -8.0% | 1961 |
| EROS@2013-11-13 | EROS | 0.042% | 7.9% | 956 |
| NEOG@2004-01-02 | NEOG | 0.042% | 7.9% | 2517 |
| CONN@2004-01-02 | CONN | 0.041% | 7.8% | 1348 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00227 | 171.6% | -0.3898% | -7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00161 | 230.9% | 0.3708% | 7.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00231 | 146.0% | -0.3369% | -6.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00208 | 130.0% | 0.2701% | 5.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00232 | 112.4% | 0.2607% | 4.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00360 | -61.9% | -0.2233% | -4.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00244 | 87.3% | -0.2133% | -4.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00188 | 103.9% | -0.1948% | -3.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00176 | 110.5% | 0.1946% | 3.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00240 | 74.3% | -0.1781% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.21 | 2.19 |

## Trials

Trials in this window, every evaluation counted: **18,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
