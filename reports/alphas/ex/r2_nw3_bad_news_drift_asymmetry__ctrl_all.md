# r2_nw3_bad_news_drift_asymmetry__ctrl_all

Control: the main's asymmetric score on every name with |z| >= 1, news or not, gated.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.50** |
| Sharpe, gross, unsmoothed | -0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.85 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.52 / -0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 15% / -6% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -1.02 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -2.30% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.64% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.50 | -0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.69 | -0.50 |
| residual Sharpe after momentum and reversal | -0.85 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.52 | -0.19 |
| rank IC x 100 | -0.02 | -0.05 |
| IC t-stat | -0.26 | -0.50 |
| P&L t-stat, gross, unsmoothed | -2.08 | -1.76 |
| Sharpe, gross, best-net half-life | -0.50 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.50 | **-0.85** | 0.35 | -0.14 | 0.53 |
| unsmoothed (h0) | -0.69 | -0.19 | 0.01 | -0.42 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.24 | 0.01 | -0.02 | -0.05 | 0.67 | 0.16 | 0.25 | 0.08 | -0.32 | -0.34 | -0.33 | -0.27 | 0.21 | 0.55 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.74 | -0.69 | -8.14% | 6.40% | 50.8% |
| 2 | -2.81 | -0.99 | -6.19% | 3.75% | 29.8% |
| 5 | -2.36 | -1.00 | -4.98% | 2.61% | 20.7% |
| 10 | -2.03 | -1.00 | -4.21% | 1.90% | 15.1% |
| 20 | -1.66 | -0.89 | -3.48% | 1.38% | 10.9% |
| 40 | -1.24 | -0.66 | -2.73% | 1.03% | 8.2% |
| 60 | -1.00 | -0.50 | -2.30% | 0.89% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.11 | -0.06 | 0.02 | 0.01 | 0.02 | 0.05 | 0.03 | 0.07 | 0.05 | -0.08 | -0.10 | 0.02 | 0.05 | 0.01 | 0.00 | -0.03 | -0.04 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -2.11 | -2.79 | -2.20 | -7.72 | -2.11 | -2.79 |
| 2013 | 0.14 | 1.27 | 0.55 | 0.78 | -4.99 | 1.27 | 0.55 |
| 2014 | -0.04 | -0.11 | -0.74 | 0.51 | -3.58 | -0.11 | -0.74 |
| 2015 | 0.13 | 0.51 | 0.05 | 0.04 | -3.84 | 0.51 | 0.05 |
| 2016 | 0.25 | -1.85 | -2.52 | 0.69 | -3.20 | -1.85 | -2.52 |
| 2017 | -0.12 | 0.20 | -0.46 | -1.01 | -5.66 | 0.20 | -0.46 |
| 2018 | -0.07 | -0.18 | -0.76 | -1.72 | -6.27 | -0.18 | -0.76 |
| 2019 | 0.09 | -1.60 | -2.21 | -0.66 | -5.08 | -1.60 | -2.21 |
| 2020 | -0.14 | -0.68 | -0.97 | -1.47 | -2.87 | -0.68 | -0.97 |
| 2021 | -0.14 | -0.73 | -1.15 | -1.38 | -4.39 | -0.73 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.50

- Top 1% of name-days: 108% of the gross P&L (15% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -1.16% against -1.16%).
- Against the market: long side -0.64% a year (Sharpe -0.44), short side -0.55% (Sharpe -0.47; positive = its names lagged the market); long share 54%. Raw: long 7.23%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.58% | -0.58 | 0.34 |
| mid | 16% | -0.19% | -0.17 | 0.34 |
| high | 34% | -0.40% | -0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.079% | 6.8% | 2285 |
| MOXC@2016-11-15 | MOXC | 0.058% | -5.0% | 85 |
| ICPT@2012-10-11 | ICPT | 0.055% | -4.7% | 2014 |
| AXSM@2015-11-19 | AXSM | 0.046% | -4.0% | 695 |
| GPAC@2015-10-29 | PRPL | -0.045% | 3.9% | 442 |
| MARA@2014-07-28 | MARA | -0.041% | 3.5% | 251 |
| MVIS@2004-01-02 | MVIS | 0.040% | -3.4% | 232 |
| SGRY@2015-10-01 | SGRY | -0.039% | 3.3% | 464 |
| TNDM@2013-11-14 | TNDM | 0.037% | -3.1% | 903 |
| Z@2011-07-20 | Z | 0.036% | -3.1% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00122 | 281.1% | 0.3437% | -3.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00372 | -91.8% | -0.3413% | 2.9% | yes |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00846 | -35.6% | 0.3016% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2772% | -2.4% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00536 | 47.2% | 0.2528% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00187 | 134.8% | -0.2522% | 2.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01188 | -21.1% | 0.2502% | -2.2% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00323 | -68.8% | 0.2221% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00150 | 145.0% | 0.2177% | -1.9% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | -0.00870 | -24.7% | 0.2152% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.69

- Top 1% of name-days: 93% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.71 (return a year -1.42% against -1.49%).
- Against the market: long side -0.91% a year (Sharpe -1.01), short side -0.59% (Sharpe -0.36; positive = its names lagged the market); long share 61%. Raw: long 6.97%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.22% | -0.22 | 0.33 |
| mid | 51% | -0.76% | -0.71 | 0.33 |
| high | 34% | -0.50% | -0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.044% | -3.0% | 1637 |
| MXWL@2004-01-02 | MXWL | 0.036% | -2.4% | 804 |
| VRTV@2014-07-02 | VRTV | -0.033% | 2.2% | 643 |
| BTE@2006-03-27 | BTE | 0.032% | -2.2% | 932 |
| GME@2004-01-02 | GME | -0.032% | 2.1% | 1920 |
| IMMU@2004-01-02 | IMMU | -0.032% | 2.1% | 716 |
| MSTR@2004-01-02 | MSTR | 0.029% | -2.0% | 1886 |
| PANL@2004-01-02 | OLED | 0.029% | -1.9% | 2042 |
| CRC@2014-12-01 | CRC | -0.028% | 1.9% | 812 |
| ITMN@2004-01-02 | ITMN | -0.028% | 1.9% | 519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00232 | 121.7% | -0.2819% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00088 | 281.1% | 0.2466% | -1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00257 | -87.3% | 0.2245% | -1.5% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00223 | 92.7% | -0.2064% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2015% | -1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00235 | 85.3% | -0.2007% | 1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00200 | 99.8% | -0.1996% | 1.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00260 | -69.2% | 0.1800% | -1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00260 | 69.2% | -0.1798% | 1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00231 | 77.5% | -0.1794% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.01 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **33,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
