# r2_in5_buy_breadth__seas_z

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before; W = 30 sessions, z-scored.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.90 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 19% / -6% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.48 |
| residual Sharpe after momentum and reversal | 0.90 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.76 |
| rank IC x 100 | 0.10 | 0.15 |
| IC t-stat | 1.06 | 1.85 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.57 |
| Sharpe, gross, best-net half-life | 0.60 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.90** | -0.21 | 0.03 | 0.28 |
| unsmoothed (h0) | 0.56 | 0.59 | -0.11 | 0.07 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.18 | -0.08 | -0.01 | -0.00 | -0.05 | -0.47 | -0.06 | -0.12 | -0.13 | 0.22 | 0.20 | 0.19 | 0.13 | -0.17 | 0.27 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.56 | -0.95% | 1.71% | 13.6% |
| 2 | -0.37 | 0.42 | -0.67% | 1.19% | 9.4% |
| 5 | -0.24 | 0.42 | -0.43% | 0.94% | 7.5% |
| 10 | -0.12 | 0.44 | -0.22% | 0.76% | 6.0% |
| 20 | 0.01 | 0.48 | 0.03% | 0.59% | 4.7% |
| 40 | 0.18 | 0.57 | 0.32% | 0.46% | 3.7% |
| 60 | 0.23 | 0.60 | 0.42% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | 0.04 | 0.04 | 0.08 | 0.08 | 0.11 | 0.10 | 0.08 | 0.09 | 0.12 | 0.08 | 0.08 | 0.06 | 0.07 | 0.05 | 0.00 | -0.03 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.75 | -1.22 | -0.29 | -1.62 | -0.75 | -1.22 |
| 2013 | 0.46 | 0.68 | 0.22 | 1.94 | 0.54 | 0.68 | 0.22 |
| 2014 | 0.19 | 0.77 | 0.25 | 0.22 | -1.16 | 0.77 | 0.25 |
| 2015 | -0.33 | -0.44 | -0.78 | -0.90 | -1.90 | -0.44 | -0.78 |
| 2016 | 0.03 | 2.49 | 2.13 | 2.27 | 1.23 | 2.49 | 2.13 |
| 2017 | -0.09 | 0.47 | 0.04 | -0.17 | -1.38 | 0.47 | 0.04 |
| 2018 | 0.06 | 0.73 | 0.28 | 0.68 | -0.52 | 0.73 | 0.28 |
| 2019 | 0.56 | 2.26 | 1.92 | 1.77 | 0.68 | 2.26 | 1.92 |
| 2020 | -0.31 | 0.19 | -0.08 | -0.38 | -1.16 | 0.19 | -0.08 |
| 2021 | 0.26 | -0.39 | -0.78 | 1.17 | 0.09 | -0.39 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 89% of the gross P&L (19% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.26% against 1.09%).
- Against the market: long side 0.34% a year (Sharpe 0.18), short side 0.71% (Sharpe 0.49; positive = its names lagged the market); long share 32%. Raw: long 8.22%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.48% | 0.45 | 0.37 |
| mid | 63% | 0.68% | 0.61 | 0.33 |
| high | -7% | -0.08% | -0.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.106% | 9.7% | 695 |
| EQT@2004-01-02 | EQT | -0.081% | -7.4% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.069% | 6.3% | 336 |
| NVAX@2004-01-02 | NVAX | -0.060% | -5.6% | 985 |
| ESPR@2013-06-26 | ESPR | 0.055% | 5.0% | 1762 |
| CLN@2004-01-02 | CLSN | 0.054% | 5.0% | 21 |
| FLGT@2016-09-29 | FLGT | -0.054% | -5.0% | 442 |
| ERI@2014-09-22 | CZR | -0.053% | -4.8% | 1177 |
| RRC@2004-01-02 | RRC | -0.050% | -4.6% | 2330 |
| TDW@2004-01-02 | TDW | -0.047% | -4.3% | 1465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00583 | -81.2% | 0.4732% | 4.4% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00191 | 145.0% | -0.2762% | -2.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00309 | -87.3% | 0.2700% | 2.5% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00317 | -75.9% | 0.2402% | 2.2% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.00652 | 35.7% | 0.2326% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00137 | 168.1% | -0.2296% | -2.1% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00378 | 60.2% | -0.2275% | -2.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00321 | 70.5% | 0.2268% | 2.1% |  |
| 2020-03-09 | CADE@2017-04-13 | CADE | 0.00712 | -30.8% | -0.2196% | -2.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00293 | 75.0% | 0.2194% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 78% of the gross P&L (23% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.08% against 1.01%).
- Against the market: long side 0.06% a year (Sharpe 0.02), short side 0.94% (Sharpe 0.51; positive = its names lagged the market); long share 6%. Raw: long 7.94%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.91% | 0.79 | 0.36 |
| mid | -12% | -0.12% | -0.10 | 0.33 |
| high | 23% | 0.23% | 0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.085% | 8.4% | 2223 |
| AXK@2004-01-02 | AXDX | 0.081% | 8.0% | 1302 |
| AXSM@2015-11-19 | AXSM | 0.071% | 7.0% | 695 |
| BKD@2005-11-22 | BKD | 0.069% | 6.8% | 2075 |
| MTSC@2004-01-02 |  | -0.065% | -6.4% | 2348 |
| FCBP@2004-01-02 | PACW | -0.063% | -6.3% | 2517 |
| WFT@2004-01-02 | WFT | 0.061% | 6.0% | 1321 |
| WATT@2014-03-28 | WATT | -0.061% | -6.0% | 669 |
| LE@2014-04-07 | LE | 0.059% | 5.9% | 1701 |
| TEX@2004-01-02 | TEX | -0.059% | -5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00333 | 168.1% | -0.5601% | -5.5% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00596 | -55.6% | 0.3308% | 3.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00358 | 86.9% | -0.3113% | -3.1% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00482 | 56.9% | -0.2742% | -2.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00327 | -75.9% | 0.2478% | 2.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00365 | 67.6% | 0.2465% | 2.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00278 | -87.3% | 0.2426% | 2.4% | yes |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00287 | -81.2% | 0.2326% | 2.3% | yes |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00409 | -54.9% | 0.2242% | 2.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00357 | -62.3% | -0.2224% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.16 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **32,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
