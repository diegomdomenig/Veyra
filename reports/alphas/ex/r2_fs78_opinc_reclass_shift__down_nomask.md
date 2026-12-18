# r2_fs78_opinc_reclass_shift__down_nomask

Downward leg only, no adoption mask.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.66 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 343% / 37% / 59% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0041 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.57 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.48 | 0.55 |
| residual Sharpe after momentum and reversal | 0.66 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.62 |
| rank IC x 100 | 0.02 | 0.26 |
| IC t-stat | 0.09 | 1.60 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.74 |
| Sharpe, gross, best-net half-life | 0.56 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.66** | -0.09 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.56 | -0.08 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.04 | -0.00 | -0.05 | 0.00 | -0.09 | 0.10 | -0.12 | -0.04 | 0.13 | 0.12 | 0.13 | 0.14 | -0.14 | 0.08 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.48 | 0.81% | 0.38% | 3.0% |
| 2 | 0.32 | 0.50 | 0.93% | 0.33% | 2.6% |
| 5 | 0.31 | 0.49 | 0.90% | 0.31% | 2.5% |
| 10 | 0.34 | 0.51 | 0.99% | 0.30% | 2.4% |
| 20 | 0.35 | 0.52 | 1.02% | 0.29% | 2.3% |
| 40 | 0.37 | 0.56 | 1.02% | 0.27% | 2.2% |
| 60 | 0.34 | 0.53 | 0.88% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.03 | 0.05 | 0.07 | 0.08 | 0.06 | 0.06 | 0.08 | 0.10 | 0.10 | 0.10 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.51 | 0.47 | 0.24 | 0.66 | 0.38 | 0.47 | 0.24 |
| 2014 | 0.16 | 0.76 | 0.55 | 0.90 | 0.65 | 0.76 | 0.55 |
| 2015 | -0.32 | -0.15 | -0.35 | -0.17 | -0.39 | -0.15 | -0.35 |
| 2016 | 0.24 | 1.74 | 1.58 | 2.05 | 1.87 | 1.74 | 1.58 |
| 2017 | 0.03 | 2.05 | 1.86 | 1.63 | 1.41 | 2.05 | 1.86 |
| 2018 | -0.11 | 0.30 | 0.06 | 0.12 | -0.20 | 0.30 | 0.06 |
| 2019 | 0.17 | 0.22 | -0.02 | 0.35 | 0.10 | 0.22 | -0.02 |
| 2020 | -0.11 | 0.57 | 0.40 | -0.05 | -0.28 | 0.57 | 0.40 |
| 2021 | -0.62 | -0.77 | -0.94 | -0.72 | -0.86 | -0.77 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: 343% of the gross P&L (37% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.53% against 1.51%).
- Against the market: long side 1.27% a year (Sharpe 0.45), short side 0.23% (Sharpe 0.16; positive = its names lagged the market); long share 84%. Raw: long 7.95%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.49% | 0.28 | 0.27 |
| mid | 39% | 0.59% | 0.36 | 0.28 |
| high | 29% | 0.43% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.316% | 20.9% | 336 |
| ENDP@2004-01-02 | ENDP | -0.299% | -19.8% | 1636 |
| SGMS@2004-01-02 | SGMS | 0.293% | 19.4% | 2226 |
| PANL@2004-01-02 | OLED | 0.267% | 17.7% | 2226 |
| TPLM@2010-11-05 | TPLM | -0.261% | -17.3% | 375 |
| VVI@2004-01-02 | VVI | 0.239% | 15.8% | 2219 |
| TLRY@2018-07-19 | TLRY | -0.217% | -14.4% | 588 |
| AQUA@2017-11-02 | AQUA | 0.187% | 12.4% | 769 |
| COH@2004-01-02 | TPR | 0.185% | 12.3% | 2226 |
| DGI@2009-05-14 |  | 0.185% | 12.3% | 1178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.02601 | 31.1% | 0.8075% | 5.4% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.02802 | 27.5% | 0.7710% | 5.1% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01518 | 48.3% | 0.7330% | 4.9% |  |
| 2015-10-30 | RNT@2004-01-02 | AAN | 0.02631 | -26.5% | -0.6963% | -4.6% |  |
| 2016-02-29 | ENDP@2004-01-02 | ENDP | 0.02974 | -21.0% | -0.6252% | -4.1% |  |
| 2013-07-25 | CROX@2006-02-08 | CROX | 0.03066 | -20.2% | -0.6193% | -4.1% |  |
| 2016-11-30 | NBR@2004-01-02 | NBR | 0.02743 | 22.2% | 0.6102% | 4.0% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | 0.02599 | -22.6% | -0.5873% | -3.9% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.02260 | 25.8% | 0.5824% | 3.9% |  |
| 2017-05-05 | PANL@2004-01-02 | OLED | 0.02436 | 23.9% | 0.5816% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 350% of the gross P&L (42% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.49% against 1.40%).
- Against the market: long side 1.34% a year (Sharpe 0.44), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 7.97%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.91% | 0.48 | 0.26 |
| mid | 14% | 0.20% | 0.11 | 0.27 |
| high | 21% | 0.29% | 0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | -0.316% | -22.5% | 1247 |
| TPLM@2010-11-05 | TPLM | -0.294% | -21.0% | 375 |
| CELH@2017-05-24 | CELH | 0.289% | 20.6% | 190 |
| DGI@2009-05-14 |  | 0.284% | 20.2% | 1178 |
| SGMS@2004-01-02 | SGMS | 0.263% | 18.7% | 2123 |
| PANL@2004-01-02 | OLED | 0.263% | 18.7% | 2123 |
| BEAT@2008-03-19 | BEAT | 0.247% | 17.6% | 990 |
| VVI@2004-01-02 | VVI | 0.239% | 17.0% | 2116 |
| EB@2018-09-20 | EB | 0.224% | 15.9% | 465 |
| RDYN@2006-06-28 | CSII | 0.218% | 15.5% | 1513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.03665 | 37.1% | 1.3611% | 9.7% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.04302 | 25.8% | 1.1085% | 7.9% |  |
| 2021-01-28 | ZYME@2017-04-28 | ZYME | 0.04354 | -21.7% | -0.9457% | -6.7% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | 0.04374 | -19.6% | -0.8570% | -6.1% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.02976 | 27.5% | 0.8187% | 5.8% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.02613 | 31.1% | 0.8114% | 5.8% |  |
| 2014-11-28 | TPLM@2010-11-05 | TPLM | 0.02998 | -25.6% | -0.7680% | -5.5% |  |
| 2020-11-09 | EB@2018-09-20 | EB | 0.02253 | 32.2% | 0.7257% | 5.2% |  |
| 2015-10-30 | RNT@2004-01-02 | AAN | 0.02693 | -26.5% | -0.7129% | -5.1% |  |
| 2021-09-14 | PTC@2004-01-02 | PAR | 0.03718 | -18.1% | -0.6717% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.20 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **40,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
