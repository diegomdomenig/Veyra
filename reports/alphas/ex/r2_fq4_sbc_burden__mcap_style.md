# r2_fq4_sbc_burden__mcap_style

Dilution yield (__mcap) residualised as __style.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.68** |
| Sharpe, gross, unsmoothed | -0.88 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.68 / -0.75 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.66 / -0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 13% / -24% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.78 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / -0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.68 | -0.44 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.88 | -0.59 |
| residual Sharpe after momentum and reversal | -0.68 | -0.37 |
| Sharpe, gross, returns clipped at ±30% | -0.66 | -0.37 |
| rank IC x 100 | -0.09 | 0.20 |
| IC t-stat | -1.01 | 1.32 |
| P&L t-stat, gross, unsmoothed | -2.78 | -1.82 |
| Sharpe, gross, best-net half-life | -0.68 | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.63 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.68 | **-0.68** | -0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.88 | -0.75 | -0.02 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.06 | -0.04 | -0.02 | -0.07 | -0.14 | 0.09 | -0.02 | 0.03 | 0.04 | 0.20 | 0.14 | 0.12 | 0.15 | -0.11 | 0.14 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | -0.88 | -2.43% | 0.60% | 4.7% |
| 2 | -1.17 | -0.82 | -2.07% | 0.37% | 2.9% |
| 5 | -1.10 | -0.77 | -1.92% | 0.32% | 2.5% |
| 10 | -1.04 | -0.73 | -1.82% | 0.29% | 2.3% |
| 20 | -1.00 | -0.70 | -1.73% | 0.28% | 2.2% |
| 40 | -0.98 | -0.68 | -1.68% | 0.27% | 2.1% |
| 60 | -1.01 | -0.71 | -1.73% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.08 | -0.08 | -0.07 | -0.07 | -0.07 | -0.06 | -0.06 | -0.05 | -0.04 | -0.05 | -0.04 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | -0.01 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.36 | -0.02 | 0.14 | -0.48 | 0.36 | -0.02 |
| 2013 | -0.11 | -0.84 | -1.22 | -0.89 | -1.47 | -0.84 | -1.22 |
| 2014 | -0.69 | -3.13 | -3.50 | -3.43 | -4.02 | -3.13 | -3.50 |
| 2015 | -0.32 | -1.91 | -2.28 | -2.34 | -2.92 | -1.91 | -2.28 |
| 2016 | -0.13 | 0.09 | -0.23 | 0.11 | -0.40 | 0.09 | -0.23 |
| 2017 | -0.18 | -0.18 | -0.50 | -0.29 | -0.81 | -0.18 | -0.50 |
| 2018 | -0.18 | -1.06 | -1.40 | -1.62 | -2.16 | -1.06 | -1.40 |
| 2019 | 0.52 | 0.66 | 0.34 | 0.74 | 0.18 | 0.66 | 0.34 |
| 2020 | -0.13 | -1.12 | -1.37 | -1.52 | -1.86 | -1.12 | -1.37 |
| 2021 | 0.13 | -0.32 | -0.54 | -0.46 | -0.80 | -0.32 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.68

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -1.12% against -1.16%).
- Against the market: long side -0.40% a year (Sharpe -0.31), short side -0.77% (Sharpe -0.60; positive = its names lagged the market); long share 34%. Raw: long 7.47%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.06% | -0.06 | 0.33 |
| mid | 36% | -0.41% | -0.44 | 0.33 |
| high | 59% | -0.69% | -0.74 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.088% | -7.6% | 565 |
| UBNT@2011-10-14 | UI | 0.074% | -6.4% | 2307 |
| MELI@2007-08-10 | MELI | 0.072% | -6.2% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.062% | -5.4% | 336 |
| ADPT@2014-06-25 | ADPT | -0.060% | 5.1% | 442 |
| LNG@2004-01-02 | LNG | -0.059% | 5.1% | 2460 |
| WLT@2004-01-02 | WLT | -0.055% | 4.7% | 670 |
| IMMU@2004-01-02 |  | 0.054% | -4.7% | 926 |
| DDS@2004-01-02 | DDS | 0.052% | -4.4% | 2517 |
| CWEI@2004-01-02 |  | 0.049% | -4.2% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00246 | 151.2% | 0.3713% | -3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00168 | 112.4% | 0.1893% | -1.6% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00224 | -71.8% | -0.1611% | 1.4% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00258 | -57.4% | -0.1483% | 1.3% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00218 | -67.2% | -0.1464% | 1.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00202 | -72.3% | -0.1459% | 1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00144 | 99.8% | 0.1435% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00124 | 114.4% | 0.1418% | -1.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00208 | -68.0% | -0.1415% | 1.2% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00293 | 48.3% | 0.1414% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.88

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe -0.88 (return a year -1.54% against -1.58%).
- Against the market: long side -0.49% a year (Sharpe -0.38), short side -1.09% (Sharpe -0.83; positive = its names lagged the market); long share 31%. Raw: long 7.39%, short -8.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | -0.12% | -0.11 | 0.33 |
| mid | 41% | -0.64% | -0.67 | 0.33 |
| high | 52% | -0.82% | -0.88 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.095% | -6.0% | 565 |
| MELI@2007-08-10 | MELI | 0.069% | -4.3% | 2517 |
| UBNT@2011-10-14 | UI | 0.068% | -4.3% | 2307 |
| ADPT@2014-06-25 | ADPT | -0.063% | 4.0% | 442 |
| LNG@2004-01-02 | LNG | -0.061% | 3.9% | 2460 |
| BLNK@2018-02-14 | BLNK | 0.053% | -3.3% | 333 |
| WLT@2004-01-02 | WLT | -0.052% | 3.3% | 670 |
| GME@2004-01-02 | GME | 0.052% | -3.3% | 2262 |
| DDS@2004-01-02 | DDS | 0.050% | -3.2% | 2517 |
| IMMU@2004-01-02 |  | 0.050% | -3.1% | 921 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00245 | 151.2% | 0.3701% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00174 | 134.8% | 0.2347% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00196 | 112.4% | 0.2198% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00177 | 92.7% | 0.1637% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00140 | 114.4% | 0.1598% | -1.0% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00218 | -71.8% | -0.1566% | 1.0% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00270 | -57.4% | -0.1550% | 1.0% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00225 | -68.0% | -0.1529% | 1.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00195 | -72.3% | -0.1413% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00081 | 170.8% | -0.1387% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.11 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **19,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
