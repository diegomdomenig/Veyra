# r2_sh26_svr_deretailed_proxy__a10_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -M_10(a), SH9's form at the main's window (the catalogue's doubt control).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 15% / -27% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.50 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.50 |
| residual Sharpe after momentum and reversal | 0.49 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.64 |
| rank IC x 100 | -0.05 | -0.04 |
| IC t-stat | -0.90 | -0.70 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.53 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.49** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.45 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.21 | -0.05 | 0.01 | -0.00 | 0.01 | 0.03 | -0.12 | -0.07 | 0.18 | -0.02 | -0.04 | -0.02 | -0.02 | 0.01 | 0.11 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.53 | 0.56 | -2.66% | 3.01% | 23.9% |
| 2 | -1.59 | 0.39 | -1.70% | 1.87% | 14.8% |
| 5 | -1.13 | 0.41 | -1.24% | 1.45% | 11.5% |
| 10 | -0.78 | 0.46 | -0.89% | 1.18% | 9.4% |
| 20 | -0.52 | 0.49 | -0.64% | 0.99% | 7.8% |
| 40 | -0.29 | 0.53 | -0.39% | 0.86% | 6.8% |
| 60 | -0.13 | 0.58 | -0.20% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.07 | -0.07 | -0.05 | -0.03 | -0.01 | -0.00 | -0.00 | 0.01 | 0.01 | 0.00 | 0.01 | 0.02 | 0.03 | 0.05 | 0.05 | 0.06 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 1.05 | 0.14 | 1.14 | -2.85 | 1.05 | 0.14 |
| 2013 | 0.28 | 0.87 | -0.10 | 1.17 | -3.27 | 0.87 | -0.10 |
| 2014 | 0.56 | 0.92 | 0.32 | 3.28 | -0.14 | 0.92 | 0.32 |
| 2015 | 0.13 | -1.05 | -1.86 | 0.73 | -2.67 | -1.05 | -1.86 |
| 2016 | -0.19 | 1.05 | 0.20 | 0.37 | -2.87 | 1.05 | 0.20 |
| 2017 | 0.07 | 0.30 | -0.56 | 1.79 | -1.91 | 0.30 | -0.56 |
| 2018 | -0.40 | 1.02 | 0.21 | -0.12 | -3.39 | 1.02 | 0.21 |
| 2019 | -0.34 | 0.28 | -0.46 | -1.57 | -4.54 | 0.28 | -0.46 |
| 2020 | -0.14 | -0.02 | -0.53 | 0.11 | -1.91 | -0.02 | -0.53 |
| 2021 | -0.21 | 1.56 | 0.99 | -0.21 | -2.70 | 1.56 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 15% of the gross P&L (15% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.09% against 0.86%).
- Against the market: long side 0.74% a year (Sharpe 0.74), short side 0.13% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 8.60%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.17% | -0.18 | 0.33 |
| mid | 53% | 0.45% | 0.45 | 0.34 |
| high | 67% | 0.57% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.127% | -14.7% | 2014 |
| AGIO@2013-07-24 | AGIO | 0.043% | 5.0% | 1868 |
| CLR@2007-05-15 | CLR | -0.040% | -4.6% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.038% | -4.4% | 545 |
| TNDM@2013-11-14 | TNDM | -0.037% | -4.2% | 903 |
| ADXS@2013-10-17 | ADXS | -0.036% | -4.2% | 653 |
| ZGNX@2010-11-23 | ZGNX | -0.036% | -4.2% | 1574 |
| CODX@2017-07-12 | CODX | 0.036% | 4.2% | 442 |
| BLNK@2018-02-14 | BLNK | -0.035% | -4.0% | 336 |
| IFRX@2017-11-08 | IFRX | 0.034% | 3.9% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00430 | 281.1% | -1.2084% | -14.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00420 | -91.8% | 0.3852% | 4.5% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00381 | 86.9% | 0.3314% | 3.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00346 | 87.3% | 0.3022% | 3.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00418 | 61.6% | -0.2578% | -3.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00328 | 76.3% | 0.2507% | 2.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00384 | 61.9% | -0.2379% | -2.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00323 | 72.7% | -0.2344% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2168% | -2.5% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00479 | 42.9% | 0.2057% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.77% against 0.59%).
- Against the market: long side 0.48% a year (Sharpe 0.83), short side 0.11% (Sharpe 0.19; positive = its names lagged the market); long share 81%. Raw: long 8.36%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.03 | 0.33 |
| mid | 53% | 0.32% | 0.47 | 0.34 |
| high | 43% | 0.25% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.035% | -6.0% | 1574 |
| HP@2004-01-02 | HP | 0.033% | 5.5% | 2517 |
| GME@2004-01-02 | GME | 0.028% | 4.8% | 2285 |
| YELL@2004-01-02 | YRCW | -0.025% | -4.3% | 1386 |
| CTMX@2015-10-08 | CTMX | -0.025% | -4.3% | 946 |
| AERI@2013-10-25 | AERI | 0.025% | 4.2% | 1723 |
| IIVI@2004-01-02 | IIVI | 0.024% | 4.1% | 2517 |
| SNTA@2007-02-06 | MDGL | -0.024% | -4.1% | 1319 |
| AGIO@2013-07-24 | AGIO | 0.024% | 4.1% | 1868 |
| MGNX@2013-10-10 | MGNX | -0.024% | -4.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2366% | -4.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2346% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1796% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00115 | 146.0% | -0.1681% | -2.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00098 | 119.6% | -0.1177% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1166% | -2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00093 | 114.4% | 0.1066% | 1.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00101 | 101.1% | 0.1026% | 1.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00100 | -91.8% | 0.0915% | 1.5% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00104 | 87.3% | 0.0909% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.00 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **64,003**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
