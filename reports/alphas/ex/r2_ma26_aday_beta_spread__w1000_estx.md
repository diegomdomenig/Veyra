# r2_ma26_aday_beta_spread__w1000_estx

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the event-day beta from every macro calendar event (FOMC, minutes, payrolls, CPI, PPI, retail, GDP), 1,000-session window, on the A-day eves only.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 13% / 27% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | -0.03 |
| residual Sharpe after momentum and reversal | 0.31 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.10 |
| rank IC x 100 | 0.29 | 0.15 |
| IC t-stat | 1.28 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.38 | -0.11 |
| Sharpe, gross, best-net half-life | 0.31 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.31** | 0.07 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.12 | 0.13 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.16 | 0.07 | -0.14 | 0.15 | -0.16 | 0.20 | 0.13 | 0.22 | -0.02 | -0.20 | -0.26 | -0.20 | -0.27 | 0.07 | 0.22 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.80 | 0.12 | -2.95% | 2.98% | 23.6% |
| 2 | -1.95 | 0.03 | -2.28% | 2.18% | 17.3% |
| 5 | -0.95 | -0.07 | -1.34% | 1.01% | 8.0% |
| 10 | -0.19 | 0.18 | -0.27% | 0.27% | 2.1% |
| 20 | -0.13 | 0.23 | -0.18% | 0.25% | 2.0% |
| 40 | -0.07 | 0.29 | -0.09% | 0.24% | 1.9% |
| 60 | -0.04 | 0.31 | -0.06% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.27 | 0.11 | 0.45 | -0.42 | 0.21 | 0.05 | 0.04 | 0.22 | 0.13 | 0.16 | 0.13 | 0.06 | 0.34 | 0.10 | 0.03 | 0.40 | -0.17 | -0.06 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.68 | 1.55 | 1.17 | -1.07 | -6.00 | 1.55 | 1.17 |
| 2013 | 0.86 | -0.71 | -1.11 | 0.25 | -5.52 | -0.71 | -1.11 |
| 2014 | 0.17 | 1.58 | 1.19 | -1.03 | -6.59 | 1.58 | 1.19 |
| 2015 | -0.58 | 1.23 | 0.88 | -1.95 | -6.06 | 1.23 | 0.88 |
| 2016 | 0.05 | -0.61 | -0.99 | -0.48 | -4.46 | -0.61 | -0.99 |
| 2017 | 0.68 | -0.56 | -1.01 | 1.30 | -5.27 | -0.56 | -1.01 |
| 2018 | 1.36 | 2.38 | 2.02 | 2.04 | -3.72 | 2.38 | 2.02 |
| 2019 | 0.79 | -0.40 | -0.76 | 1.22 | -5.02 | -0.40 | -0.76 |
| 2020 | 0.09 | 1.14 | 0.83 | 0.53 | -2.88 | 1.14 | 0.83 |
| 2021 | 0.20 | -2.72 | -3.07 | -0.01 | -4.82 | -2.72 | -3.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -24% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.45% against 0.43%).
- Against the market: long side 0.56% a year (Sharpe 0.57), short side -0.13% (Sharpe -0.14; positive = its names lagged the market); long share 129%. Raw: long 8.43%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 182% | 0.79% | 0.77 | 0.36 |
| mid | -119% | -0.52% | -0.43 | 0.32 |
| high | 38% | 0.16% | 0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGRY@2015-10-01 | SGRY | 0.068% | 15.7% | 461 |
| FLGT@2016-09-29 | FLGT | 0.057% | 13.2% | 441 |
| POOL@2004-01-02 | POOL | 0.053% | 12.1% | 2517 |
| SNPS@2004-01-02 | SNPS | -0.051% | -11.8% | 2517 |
| GME@2004-01-02 | GME | -0.050% | -11.6% | 2283 |
| DXCM@2005-04-14 | DXCM | -0.043% | -9.9% | 2517 |
| ROLL@2005-08-10 | ROLL | 0.043% | 9.9% | 2517 |
| APPF@2015-06-26 | APPF | -0.041% | -9.5% | 988 |
| MKTX@2004-11-05 | MKTX | 0.041% | 9.5% | 2517 |
| PCYC@2004-01-02 |  | 0.040% | 9.4% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-23 | GEB@2004-01-02 | INO | -0.00475 | 41.0% | -0.1945% | -4.5% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00451 | 35.9% | -0.1617% | -3.7% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00208 | -73.5% | 0.1526% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1505% | 3.5% |  |
| 2020-11-10 | GEB@2004-01-02 | INO | -0.00423 | 35.4% | -0.1498% | -3.5% |  |
| 2020-06-25 | GEB@2004-01-02 | INO | -0.00483 | 30.9% | -0.1493% | -3.5% |  |
| 2020-11-09 | HAQ.U@2005-07-29 | ALT | -0.00375 | -37.1% | 0.1390% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1371% | -3.2% |  |
| 2021-02-01 | GEB@2004-01-02 | INO | -0.00393 | 33.0% | -0.1298% | -3.0% |  |
| 2020-07-01 | GEB@2004-01-02 | INO | -0.00484 | -26.8% | 0.1298% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.07% against 0.06%).
- Against the market: long side 0.09% a year (Sharpe 0.22), short side -0.03% (Sharpe -0.09; positive = its names lagged the market); long share 148%. Raw: long 2.17%, short -2.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 285% | 0.18% | 0.45 | 0.04 |
| mid | -156% | -0.10% | -0.25 | 0.04 |
| high | -30% | -0.02% | -0.08 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLB@2004-01-02 | CLB | 0.020% | 32.6% | 310 |
| ERTS@2004-01-02 | EA | -0.016% | -25.8% | 310 |
| GME@2004-01-02 | GME | -0.015% | -24.6% | 284 |
| PANL@2004-01-02 | OLED | 0.013% | 21.7% | 310 |
| IRBT@2005-11-09 | IRBT | -0.013% | -20.6% | 310 |
| NBR@2004-01-02 | NBR | 0.012% | 19.6% | 256 |
| GHDX@2005-09-29 |  | 0.011% | 17.9% | 246 |
| PODD@2007-05-15 | PODD | 0.011% | 17.8% | 310 |
| X@2004-01-02 | X | 0.011% | 17.7% | 310 |
| TRGP@2010-12-07 | TRGP | -0.011% | -17.6% | 260 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00070 | 96.0% | -0.0668% | -10.8% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | -0.00147 | -45.3% | 0.0665% | 10.7% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00175 | 35.9% | -0.0629% | -10.2% |  |
| 2015-11-17 | ARG@2004-01-02 | ARG | -0.00197 | 29.4% | -0.0577% | -9.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00042 | 134.8% | -0.0561% | -9.1% |  |
| 2014-02-20 | UNTD@2004-01-02 | UNTD | -0.00185 | 29.5% | -0.0546% | -8.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00052 | 101.1% | -0.0529% | -8.5% |  |
| 2018-11-02 | CPS@2013-10-17 | CPS | 0.00215 | -24.1% | -0.0517% | -8.3% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | 0.00118 | 42.8% | 0.0506% | 8.2% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00085 | 59.0% | -0.0502% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.22 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **63,975**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
