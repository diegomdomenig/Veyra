# r2_fq88_qmj_legs__pay_xmains

Doubt test: PAY at equal FQ2 and FQ86 mains, rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1313% / 12% / 703% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.09 |
| residual Sharpe after momentum and reversal | 0.34 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.05 |
| rank IC x 100 | -0.07 | 0.23 |
| IC t-stat | -0.72 | 1.67 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.28 |
| Sharpe, gross, best-net half-life | -0.02 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.02 | **0.34** | -0.26 | -0.04 | 0.37 |
| unsmoothed (h0) | -0.08 | 0.21 | -0.30 | 0.01 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | -0.25 | -0.01 | 0.01 | -0.08 | -0.56 | 0.09 | -0.50 | -0.02 | 0.51 | 0.34 | 0.36 | 0.30 | -0.41 | 0.59 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.08 | -0.83% | 0.42% | 3.3% |
| 2 | -0.36 | -0.08 | -0.75% | 0.33% | 2.6% |
| 5 | -0.36 | -0.09 | -0.74% | 0.30% | 2.4% |
| 10 | -0.34 | -0.08 | -0.70% | 0.29% | 2.3% |
| 20 | -0.31 | -0.05 | -0.63% | 0.28% | 2.2% |
| 40 | -0.30 | -0.04 | -0.59% | 0.26% | 2.1% |
| 60 | -0.29 | -0.02 | -0.55% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.06 | -0.06 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.03 | -0.02 | -0.01 | -0.01 | -0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.04 | -0.37 | 0.32 | -0.26 | 0.04 | -0.37 |
| 2013 | -0.09 | -1.11 | -1.59 | -1.10 | -1.72 | -1.11 | -1.59 |
| 2014 | 0.18 | 0.26 | -0.14 | -0.29 | -0.78 | 0.26 | -0.14 |
| 2015 | -0.36 | -0.47 | -0.81 | -0.68 | -1.04 | -0.47 | -0.81 |
| 2016 | 0.50 | 1.18 | 0.93 | 1.48 | 1.17 | 1.18 | 0.93 |
| 2017 | -0.48 | -1.15 | -1.44 | -1.42 | -1.79 | -1.15 | -1.44 |
| 2018 | -0.17 | -0.17 | -0.47 | -0.05 | -0.43 | -0.17 | -0.47 |
| 2019 | -0.19 | 0.29 | 0.01 | 0.20 | -0.12 | 0.29 | 0.01 |
| 2020 | -0.62 | -0.66 | -0.84 | -0.62 | -0.83 | -0.66 | -0.84 |
| 2021 | 0.26 | 0.96 | 0.75 | 0.76 | 0.49 | 0.96 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.02

- Top 1% of name-days: -1313% of the gross P&L (12% of the absolute contributions); top 10 names: 703%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.06% against -0.04%).
- Against the market: long side 0.47% a year (Sharpe 0.42), short side -0.52% (Sharpe -0.39; positive = its names lagged the market); long share -933%. Raw: long 8.34%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 192% | -0.09% | -0.11 | 0.31 |
| mid | 708% | -0.31% | -0.35 | 0.33 |
| high | -800% | 0.36% | 0.32 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.071% | 160.3% | 2478 |
| AMZN@2004-01-02 | AMZN | -0.057% | 128.7% | 2517 |
| EPAM@2012-02-08 | EPAM | -0.049% | 109.8% | 2098 |
| SEDG@2015-03-26 | SEDG | -0.049% | 109.3% | 1421 |
| CDN@2004-01-02 | CDNS | -0.047% | 104.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.045% | -102.1% | 2328 |
| W@2014-10-02 | W | -0.043% | 95.9% | 1543 |
| ALGN@2004-01-02 | ALGN | -0.043% | 95.8% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.042% | 94.5% | 1471 |
| MANH@2004-01-02 | MANH | 0.042% | -93.8% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00233 | 199.7% | 0.4662% | -105.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3128% | 70.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 130.4% | 0.2086% | -47.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00154 | 124.5% | 0.1920% | -43.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00150 | 114.4% | -0.1721% | 38.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00192 | 71.9% | 0.1382% | -31.1% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00183 | 71.9% | 0.1315% | -29.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00126 | 99.8% | -0.1257% | 28.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1211% | 27.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00164 | -72.3% | -0.1188% | 26.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -368% of the gross P&L (12% of the absolute contributions); top 10 names: 194%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.18% against -0.16%).
- Against the market: long side 0.39% a year (Sharpe 0.33), short side -0.55% (Sharpe -0.38; positive = its names lagged the market); long share -241%. Raw: long 8.27%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | 0.01% | 0.02 | 0.31 |
| mid | 188% | -0.31% | -0.33 | 0.33 |
| high | -80% | 0.13% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | 45.2% | 2420 |
| AMZN@2004-01-02 | AMZN | -0.055% | 33.7% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.054% | 33.0% | 989 |
| EPAM@2012-02-08 | EPAM | -0.047% | 28.8% | 2098 |
| SEDG@2015-03-26 | SEDG | -0.045% | 27.7% | 1421 |
| CDN@2004-01-02 | CDNS | -0.042% | 25.8% | 2517 |
| W@2014-10-02 | W | -0.040% | 24.7% | 1543 |
| MANH@2004-01-02 | MANH | 0.040% | -24.3% | 2416 |
| MSTR@2004-01-02 | MSTR | 0.038% | -23.5% | 2420 |
| CSGP@2004-01-02 | CSGP | -0.038% | 23.2% | 2418 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00190 | 199.7% | 0.3802% | -23.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.3020% | 18.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00187 | 130.4% | 0.2438% | -14.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00151 | 124.5% | 0.1875% | -11.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00141 | 114.4% | -0.1611% | 9.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1247% | 7.6% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00215 | 55.5% | 0.1192% | -7.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00155 | 75.0% | 0.1163% | -7.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00088 | 130.0% | -0.1145% | 7.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00117 | 97.6% | -0.1144% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.19 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **85,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
