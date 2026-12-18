# r2_fs78_opinc_reclass_shift__down_cnt

Downward leg only, binary: +1 per downward recast (clipped at 3).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.73 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.75 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 48% / 85% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0140 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / 0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.73 |
| residual Sharpe after momentum and reversal | 0.73 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.80 |
| rank IC x 100 | 0.10 | 0.21 |
| IC t-stat | 0.52 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.07 | 2.30 |
| Sharpe, gross, best-net half-life | 0.71 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.65 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.71 | **0.73** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.66 | 0.68 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.02 | 0.01 | -0.02 | 0.01 | 0.01 | 0.05 | -0.04 | -0.01 | 0.03 | 0.06 | 0.06 | 0.05 | -0.09 | 0.02 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.66 | 1.63% | 0.38% | 3.0% |
| 2 | 0.55 | 0.71 | 1.85% | 0.34% | 2.7% |
| 5 | 0.54 | 0.69 | 1.85% | 0.32% | 2.5% |
| 10 | 0.54 | 0.69 | 1.88% | 0.32% | 2.5% |
| 20 | 0.50 | 0.65 | 1.74% | 0.31% | 2.5% |
| 40 | 0.43 | 0.59 | 1.48% | 0.30% | 2.4% |
| 60 | 0.48 | 0.63 | 1.57% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.10 | 0.15 | 0.18 | 0.18 | 0.14 | 0.16 | 0.18 | 0.19 | 0.21 | 0.21 | 0.24 | 0.22 | 0.22 | 0.23 | 0.21 | 0.23 | 0.23 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.51 | 0.71 | 0.45 | 0.67 | 0.39 | 0.71 | 0.45 |
| 2014 | 0.16 | 0.87 | 0.65 | 0.91 | 0.66 | 0.87 | 0.65 |
| 2015 | -0.31 | -0.20 | -0.40 | -0.17 | -0.39 | -0.20 | -0.40 |
| 2016 | 0.24 | 1.96 | 1.80 | 2.05 | 1.87 | 1.96 | 1.80 |
| 2017 | 0.02 | 1.92 | 1.72 | 1.64 | 1.42 | 1.92 | 1.72 |
| 2018 | -0.48 | 1.27 | 1.08 | 1.32 | 1.12 | 1.27 | 1.08 |
| 2019 | 1.09 | 1.39 | 1.25 | 1.40 | 1.24 | 1.39 | 1.25 |
| 2020 | 0.49 | 0.39 | 0.25 | -0.00 | -0.16 | 0.39 | 0.25 |
| 2021 | -0.65 | -0.85 | -0.98 | -0.72 | -0.86 | -0.85 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.71

- Top 1% of name-days: 280% of the gross P&L (48% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.51% against 2.39%).
- Against the market: long side 2.16% a year (Sharpe 0.61), short side 0.21% (Sharpe 0.12; positive = its names lagged the market); long share 91%. Raw: long 8.95%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.82% | 0.79 | 0.27 |
| mid | 24% | 0.57% | 0.25 | 0.26 |
| high | 0% | 0.00% | 0.00 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BEAT@2008-03-19 |  | 0.511% | 21.4% | 888 |
| EB@2018-09-20 | EB | 0.375% | 15.7% | 473 |
| COHU@2004-01-02 | COHU | 0.363% | 15.2% | 574 |
| TPLM@2010-11-05 | TPLM | -0.308% | -12.9% | 375 |
| BLNK@2018-02-14 | BLNK | 0.306% | 12.8% | 241 |
| DVN@2004-01-02 | DVN | -0.301% | -12.6% | 1251 |
| PANL@2004-01-02 | OLED | 0.282% | 11.8% | 2025 |
| REGI@2012-01-19 | REGI | 0.279% | 11.7% | 1897 |
| DAR@2004-01-02 | DAR | 0.271% | 11.3% | 2025 |
| DGI@2009-05-14 |  | 0.266% | 11.1% | 1178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03640 | 37.1% | 1.3518% | 5.7% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03930 | 32.2% | 1.2661% | 5.3% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04297 | 25.8% | 1.1072% | 4.6% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02215 | -45.8% | -1.0155% | -4.3% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02586 | 37.0% | 0.9577% | 4.0% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02554 | 37.4% | 0.9562% | 4.0% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04363 | -21.7% | -0.9477% | -4.0% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02570 | 36.0% | 0.9240% | 3.9% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | 0.04355 | -19.6% | -0.8532% | -3.6% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.02765 | -30.5% | -0.8424% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 291% of the gross P&L (48% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.35% against 2.22%).
- Against the market: long side 2.04% a year (Sharpe 0.58), short side 0.16% (Sharpe 0.09; positive = its names lagged the market); long share 93%. Raw: long 8.75%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.86% | 0.80 | 0.27 |
| mid | 16% | 0.36% | 0.16 | 0.25 |
| high | -0% | -0.00% | -0.00 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BEAT@2008-03-19 | BEAT | 0.537% | 24.2% | 880 |
| EB@2018-09-20 | EB | 0.421% | 19.0% | 465 |
| COHU@2004-01-02 | COHU | 0.341% | 15.4% | 562 |
| DVN@2004-01-02 | DVN | -0.316% | -14.2% | 1247 |
| TPLM@2010-11-05 | TPLM | -0.296% | -13.4% | 375 |
| CELH@2017-05-24 | CELH | 0.288% | 13.0% | 190 |
| DGI@2009-05-14 |  | 0.286% | 12.9% | 1178 |
| REGI@2012-01-19 | REGI | 0.282% | 12.7% | 1885 |
| PANL@2004-01-02 | OLED | 0.265% | 11.9% | 2013 |
| DAR@2004-01-02 | DAR | 0.258% | 11.7% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EB@2018-09-20 | EB | 0.04509 | 32.2% | 1.4524% | 6.6% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03660 | 37.1% | 1.3592% | 6.1% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02633 | -45.8% | -1.2069% | -5.4% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04300 | 25.8% | 1.1079% | 5.0% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02581 | 37.4% | 0.9663% | 4.4% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02674 | 36.0% | 0.9615% | 4.3% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04364 | -21.7% | -0.9479% | -4.3% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02495 | 37.0% | 0.9239% | 4.2% |  |
| 2020-11-09 | JBLU@2004-01-02 | JBLU | 0.04187 | 21.7% | 0.9086% | 4.1% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.02982 | -30.5% | -0.9085% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.21 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **40,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
