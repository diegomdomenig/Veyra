# r2_ma15_overnight_macro_gap__gap_ctrl

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: control: the raw gap IMPon minus the stock's residual move to 15:30 (the catalogue warns it is mostly own-move reversal).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.08 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -2.29 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 29.2% |
| cost-model cost a year | 11.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / 0.70% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.81 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.69 | 0.46 |
| residual Sharpe after momentum and reversal | 0.68 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.85 |
| rank IC x 100 | 0.54 | 0.48 |
| IC t-stat | 3.24 | 2.67 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.27 |
| Sharpe, gross, best-net half-life | 0.76 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.12 |
| best-net half-life | 20 | 60 |
| style R² | 0.70 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.02 | **0.68** | -0.03 | 0.85 | 0.67 |
| unsmoothed (h0) | 0.69 | 0.41 | 0.04 | 0.28 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.36 | 0.06 | -0.10 | 0.08 | 0.24 | -0.28 | -0.72 | -0.03 | -0.31 | 0.12 | 0.27 | 0.13 | 0.17 | -0.01 | 0.70 | -1.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.09 | 0.69 | -14.84% | 16.59% | 131.6% |
| 2 | -1.78 | 0.98 | -6.69% | 10.11% | 80.2% |
| 5 | -0.83 | 1.02 | -3.22% | 6.93% | 55.0% |
| 10 | -0.43 | 0.96 | -1.64% | 5.06% | 40.2% |
| 20 | -0.30 | 0.76 | -1.10% | 3.68% | 29.2% |
| 40 | -0.30 | 0.50 | -1.12% | 2.71% | 21.5% |
| 60 | -0.34 | 0.35 | -1.27% | 2.31% | 18.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | -0.14 | -0.08 | 0.10 | -0.13 | -0.20 | -0.04 | -0.04 | -0.07 | -0.20 | -0.07 | 0.10 | 0.06 | 0.09 | -0.14 | -0.06 | 0.04 | -0.02 | -0.06 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 2.71 | -1.37 | 0.61 | -9.99 | 2.80 | 0.93 |
| 2013 | 0.43 | 1.59 | -3.15 | 0.47 | -11.00 | 0.77 | -1.49 |
| 2014 | 0.69 | 0.80 | -2.28 | 1.10 | -8.22 | 0.03 | -1.64 |
| 2015 | 0.80 | 0.43 | -2.56 | 1.11 | -7.28 | -0.73 | -2.04 |
| 2016 | 1.40 | 1.94 | -0.89 | 3.24 | -4.22 | 1.95 | 0.50 |
| 2017 | 0.68 | 1.07 | -2.89 | 1.29 | -8.63 | 0.14 | -1.62 |
| 2018 | 0.11 | 1.27 | -2.21 | 0.59 | -8.14 | -0.11 | -1.73 |
| 2019 | 0.27 | 0.06 | -2.87 | -0.34 | -8.40 | 1.17 | -0.36 |
| 2020 | 0.65 | 1.83 | 1.05 | 0.53 | -2.04 | 1.30 | 0.82 |
| 2021 | 0.34 | 0.51 | -0.93 | 0.15 | -4.48 | 0.80 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.02

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.99% against 3.96%).
- Against the market: long side 2.39% a year (Sharpe 1.06), short side 1.57% (Sharpe 0.83; positive = its names lagged the market); long share 60%. Raw: long 10.25%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.23% | 0.81 | 0.32 |
| mid | 40% | 1.56% | 1.06 | 0.34 |
| high | 29% | 1.16% | 0.69 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.045% | 1.1% | 1740 |
| BZH@2004-01-02 | BZH | 0.042% | 1.1% | 1992 |
| SGMS@2004-01-02 | SGMS | -0.042% | -1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.039% | -1.0% | 1340 |
| MBI@2004-01-02 | MBI | -0.037% | -0.9% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.036% | 0.9% | 1320 |
| SPPI@2004-01-02 | SPPI | 0.036% | 0.9% | 1592 |
| ITCI@2014-01-31 | ITCI | -0.035% | -0.9% | 1278 |
| STRP@2013-08-01 |  | -0.035% | -0.9% | 248 |
| OMI@2004-01-02 | OMI | 0.035% | 0.9% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00279 | 119.6% | 0.3340% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00212 | 146.0% | 0.3091% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00151 | 193.5% | -0.2925% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00208 | 134.8% | -0.2809% | -0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00195 | 130.4% | 0.2546% | 0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00249 | 96.0% | -0.2389% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00134 | 170.8% | 0.2291% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00142 | 151.2% | -0.2146% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00139 | 145.0% | 0.2020% | 0.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00176 | 106.0% | 0.1867% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.09% against 2.00%).
- Against the market: long side 1.23% a year (Sharpe 0.71), short side 0.77% (Sharpe 0.50; positive = its names lagged the market); long share 61%. Raw: long 9.11%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 1.92% | 1.52 | 0.32 |
| mid | 15% | 0.31% | 0.23 | 0.34 |
| high | -11% | -0.22% | -0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.075% | -3.7% | 1383 |
| ASPS@2009-08-10 | ASPS | -0.065% | -3.2% | 1871 |
| GES@2004-01-02 | GES | 0.049% | 2.5% | 2517 |
| MBI@2004-01-02 | MBI | -0.047% | -2.4% | 2517 |
| AMC@2013-12-18 | AMC | -0.044% | -2.2% | 1173 |
| Z@2011-07-20 | Z | -0.043% | -2.1% | 2076 |
| PCG@2004-01-02 | PCG | -0.039% | -1.9% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.037% | 1.8% | 2515 |
| OCN@2004-01-02 | OCN | -0.037% | -1.8% | 1125 |
| CHUY@2012-07-24 | CHUY | 0.035% | 1.8% | 1766 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00173 | 134.8% | -0.2335% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00131 | 171.6% | -0.2252% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1990% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00126 | 151.2% | -0.1906% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00116 | 146.0% | 0.1692% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00131 | 124.5% | 0.1637% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00148 | 108.0% | 0.1602% | 0.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00159 | 92.4% | -0.1471% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1471% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00110 | 130.0% | -0.1428% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.25 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **25,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
