# r2_fs78_opinc_reclass_shift__down_q10

Downward leg only, recasts first shown in a 10-Q.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 266% / 48% / 135% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0192 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.84% |
| daily turnover | 2.2% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.40% / -0.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.76 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.48 | 0.51 |
| residual Sharpe after momentum and reversal | 0.69 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.78 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.04 | 0.08 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.71 |
| Sharpe, gross, best-net half-life | 0.66 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.67 |
| best-net half-life | 60 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.69** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.51 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.02 | -0.02 | 0.00 | 0.00 | -0.01 | 0.05 | -0.04 | 0.03 | 0.03 | 0.07 | 0.08 | 0.07 | -0.07 | 0.02 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.48 | 1.06% | 0.28% | 2.2% |
| 2 | 0.37 | 0.50 | 1.15% | 0.25% | 2.0% |
| 5 | 0.40 | 0.52 | 1.27% | 0.25% | 2.0% |
| 10 | 0.49 | 0.61 | 1.59% | 0.25% | 2.0% |
| 20 | 0.51 | 0.63 | 1.69% | 0.25% | 2.0% |
| 40 | 0.46 | 0.59 | 1.60% | 0.26% | 2.1% |
| 60 | 0.53 | 0.66 | 1.84% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.03 | 0.05 | 0.08 | 0.08 | 0.04 | 0.01 | 0.07 | 0.08 | 0.11 | 0.07 | 0.09 | 0.07 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.03 | 0.53 | 0.37 | 0.04 | -0.15 | 0.53 | 0.37 |
| 2014 | -0.13 | 0.50 | 0.31 | 0.62 | 0.40 | 0.50 | 0.31 |
| 2015 | -0.16 | 0.13 | -0.04 | 0.13 | -0.05 | 0.13 | -0.04 |
| 2016 | 0.01 | 1.29 | 1.15 | 0.56 | 0.44 | 1.29 | 1.15 |
| 2017 | -0.18 | 1.51 | 1.33 | 1.67 | 1.45 | 1.51 | 1.33 |
| 2018 | -0.64 | 0.89 | 0.73 | 1.19 | 1.03 | 0.89 | 0.73 |
| 2019 | 0.11 | 0.95 | 0.80 | 0.78 | 0.66 | 0.95 | 0.80 |
| 2020 | 0.68 | 0.92 | 0.80 | -0.06 | -0.19 | 0.92 | 0.80 |
| 2021 | nan | -0.51 | -0.59 | n/a | n/a | -0.51 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 266% of the gross P&L (48% of the absolute contributions); top 10 names: 135%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 2.35% against 2.29%).
- Against the market: long side 2.40% a year (Sharpe 0.64), short side -0.12% (Sharpe -0.06; positive = its names lagged the market); long share 105%. Raw: long 8.07%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.62% | 0.27 | 0.24 |
| mid | 38% | 0.87% | 0.37 | 0.24 |
| high | 35% | 0.80% | 0.40 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.857% | 37.4% | 164 |
| COHU@2004-01-02 | COHU | 0.678% | 29.6% | 432 |
| DAR@2004-01-02 | DAR | 0.455% | 19.9% | 1808 |
| PANL@2004-01-02 | OLED | 0.385% | 16.8% | 1808 |
| COH@2004-01-02 | TPR | 0.349% | 15.2% | 1808 |
| EB@2018-09-20 | EB | 0.343% | 15.0% | 369 |
| TPLM@2010-11-05 | TPLM | -0.321% | -14.0% | 375 |
| PH@2004-01-02 | PH | 0.314% | 13.7% | 1808 |
| REGI@2012-01-19 | REGI | 0.294% | 12.8% | 1786 |
| CAS@2004-01-02 | CAS | -0.273% | -11.9% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.03733 | 48.3% | 1.8029% | 7.9% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03433 | 37.0% | 1.2709% | 5.6% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.04351 | 27.5% | 1.1969% | 5.2% |  |
| 2021-01-26 | BLNK@2018-02-14 | BLNK | 0.03659 | 32.5% | 1.1877% | 5.2% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.03513 | 31.1% | 1.0909% | 4.8% |  |
| 2020-12-22 | BLNK@2018-02-14 | BLNK | 0.03720 | 28.9% | 1.0749% | 4.7% |  |
| 2015-10-30 | RNT@2004-01-02 | AAN | 0.03953 | -26.5% | -1.0463% | -4.6% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03077 | 32.2% | 0.9913% | 4.3% |  |
| 2017-05-05 | PANL@2004-01-02 | OLED | 0.04126 | 23.9% | 0.9850% | 4.3% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | 0.03507 | 28.0% | 0.9831% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 247% of the gross P&L (51% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.54% against 1.48%).
- Against the market: long side 1.60% a year (Sharpe 0.49), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 108%. Raw: long 4.61%, short -3.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.83% | 0.38 | 0.18 |
| mid | 39% | 0.58% | 0.27 | 0.19 |
| high | 5% | 0.07% | 0.04 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.446% | 30.2% | 1379 |
| PANL@2004-01-02 | OLED | 0.411% | 27.8% | 1401 |
| TPLM@2010-11-05 | TPLM | -0.403% | -27.3% | 375 |
| DAR@2004-01-02 | DAR | 0.318% | 21.6% | 1401 |
| REZI@2018-10-29 | REZI | -0.226% | -15.3% | 99 |
| CAS@2004-01-02 | CAS | -0.204% | -13.9% | 397 |
| ASPS@2009-08-10 | ASPS | 0.203% | 13.8% | 1400 |
| BSFT@2010-06-16 |  | 0.194% | 13.2% | 965 |
| DXCM@2005-04-14 | DXCM | 0.192% | 13.0% | 1401 |
| NBR@2004-01-02 | NBR | 0.171% | 11.6% | 1201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.03977 | 31.1% | 1.2350% | 8.4% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.04352 | 27.5% | 1.1974% | 8.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03183 | 37.0% | 1.1785% | 8.0% |  |
| 2015-10-30 | RNT@2004-01-02 | AAN | 0.04423 | -26.5% | -1.1706% | -7.9% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.03691 | -30.5% | -1.1246% | -7.6% |  |
| 2014-11-28 | TPLM@2010-11-05 | TPLM | 0.03966 | -25.6% | -1.0160% | -6.9% |  |
| 2020-03-18 | AQUA@2017-11-02 | AQUA | 0.03452 | -28.9% | -0.9974% | -6.8% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.03437 | 28.0% | 0.9624% | 6.5% |  |
| 2017-05-05 | PANL@2004-01-02 | OLED | 0.03858 | 23.9% | 0.9210% | 6.3% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | 0.03199 | 28.0% | 0.8968% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.35 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **40,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
