# r2_fs78_opinc_reclass_shift__down_filing

Downward leg only, one value per filing (the largest recast).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.72 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.74 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 280% / 48% / 86% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0143 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.70 |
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
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.66 | 0.73 |
| residual Sharpe after momentum and reversal | 0.72 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.80 |
| rank IC x 100 | 0.10 | 0.20 |
| IC t-stat | 0.51 | 1.14 |
| P&L t-stat, gross, unsmoothed | 2.07 | 2.30 |
| Sharpe, gross, best-net half-life | 0.70 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.65 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.72** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.66 | 0.68 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.02 | 0.01 | -0.02 | 0.01 | 0.01 | 0.05 | -0.04 | -0.01 | 0.03 | 0.06 | 0.06 | 0.05 | -0.09 | 0.02 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.66 | 1.63% | 0.38% | 3.1% |
| 2 | 0.55 | 0.70 | 1.85% | 0.34% | 2.7% |
| 5 | 0.54 | 0.69 | 1.85% | 0.32% | 2.5% |
| 10 | 0.54 | 0.69 | 1.87% | 0.32% | 2.5% |
| 20 | 0.50 | 0.65 | 1.73% | 0.31% | 2.5% |
| 40 | 0.43 | 0.59 | 1.48% | 0.30% | 2.4% |
| 60 | 0.48 | 0.63 | 1.57% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.10 | 0.15 | 0.18 | 0.17 | 0.14 | 0.16 | 0.17 | 0.19 | 0.21 | 0.21 | 0.23 | 0.22 | 0.21 | 0.22 | 0.21 | 0.23 | 0.23 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.51 | 0.70 | 0.44 | 0.66 | 0.38 | 0.70 | 0.44 |
| 2014 | 0.16 | 0.86 | 0.63 | 0.90 | 0.65 | 0.86 | 0.63 |
| 2015 | -0.32 | -0.20 | -0.40 | -0.18 | -0.39 | -0.20 | -0.40 |
| 2016 | 0.24 | 1.96 | 1.80 | 2.05 | 1.87 | 1.96 | 1.80 |
| 2017 | 0.02 | 1.91 | 1.71 | 1.63 | 1.41 | 1.91 | 1.71 |
| 2018 | -0.48 | 1.28 | 1.09 | 1.33 | 1.13 | 1.28 | 1.09 |
| 2019 | 1.09 | 1.39 | 1.25 | 1.40 | 1.25 | 1.39 | 1.25 |
| 2020 | 0.49 | 0.39 | 0.25 | -0.01 | -0.17 | 0.39 | 0.25 |
| 2021 | -0.65 | -0.85 | -0.98 | -0.72 | -0.86 | -0.85 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: 280% of the gross P&L (48% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.50% against 2.39%).
- Against the market: long side 2.16% a year (Sharpe 0.61), short side 0.21% (Sharpe 0.12; positive = its names lagged the market); long share 91%. Raw: long 8.95%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.81% | 0.79 | 0.27 |
| mid | 24% | 0.57% | 0.25 | 0.26 |
| high | -0% | -0.00% | -0.00 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BEAT@2008-03-19 |  | 0.513% | 21.5% | 888 |
| EB@2018-09-20 | EB | 0.374% | 15.7% | 473 |
| COHU@2004-01-02 | COHU | 0.363% | 15.2% | 574 |
| BLNK@2018-02-14 | BLNK | 0.307% | 12.8% | 241 |
| TPLM@2010-11-05 | TPLM | -0.305% | -12.8% | 375 |
| DVN@2004-01-02 | DVN | -0.300% | -12.6% | 1251 |
| PANL@2004-01-02 | OLED | 0.280% | 11.7% | 2025 |
| REGI@2012-01-19 | REGI | 0.279% | 11.7% | 1897 |
| DAR@2004-01-02 | DAR | 0.270% | 11.3% | 2025 |
| DGI@2009-05-14 |  | 0.262% | 11.0% | 1178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03650 | 37.1% | 1.3552% | 5.7% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.03917 | 32.2% | 1.2618% | 5.3% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04304 | 25.8% | 1.1090% | 4.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02247 | -45.8% | -1.0300% | -4.3% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02590 | 37.4% | 0.9697% | 4.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02562 | 37.0% | 0.9485% | 4.0% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04347 | -21.7% | -0.9441% | -4.0% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02606 | 36.0% | 0.9370% | 3.9% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | 0.04374 | -19.6% | -0.8570% | -3.6% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.02762 | -30.5% | -0.8416% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 292% of the gross P&L (48% of the absolute contributions); top 10 names: 93%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.34% against 2.21%).
- Against the market: long side 2.04% a year (Sharpe 0.58), short side 0.16% (Sharpe 0.09; positive = its names lagged the market); long share 93%. Raw: long 8.74%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.86% | 0.80 | 0.27 |
| mid | 17% | 0.37% | 0.16 | 0.25 |
| high | -0% | -0.01% | -0.00 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BEAT@2008-03-19 | BEAT | 0.539% | 24.3% | 880 |
| EB@2018-09-20 | EB | 0.420% | 19.0% | 465 |
| COHU@2004-01-02 | COHU | 0.342% | 15.5% | 562 |
| DVN@2004-01-02 | DVN | -0.315% | -14.2% | 1247 |
| TPLM@2010-11-05 | TPLM | -0.293% | -13.2% | 375 |
| CELH@2017-05-24 | CELH | 0.288% | 13.0% | 190 |
| REGI@2012-01-19 | REGI | 0.283% | 12.8% | 1885 |
| DGI@2009-05-14 |  | 0.282% | 12.8% | 1178 |
| PANL@2004-01-02 | OLED | 0.263% | 11.9% | 2013 |
| SGMS@2004-01-02 | SGMS | 0.259% | 11.7% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | EB@2018-09-20 | EB | 0.04501 | 32.2% | 1.4499% | 6.6% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03669 | 37.1% | 1.3626% | 6.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.02670 | -45.8% | -1.2240% | -5.5% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04307 | 25.8% | 1.1097% | 5.0% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.02617 | 37.4% | 0.9799% | 4.4% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.02712 | 36.0% | 0.9750% | 4.4% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04347 | -21.7% | -0.9443% | -4.3% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02472 | 37.0% | 0.9152% | 4.1% |  |
| 2020-08-06 | ASPS@2009-08-10 | ASPS | 0.02979 | -30.5% | -0.9076% | -4.1% |  |
| 2020-11-09 | JBLU@2004-01-02 | JBLU | 0.04166 | 21.7% | 0.9041% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.21 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **40,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
