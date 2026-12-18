# r2_fl31_voluntary_disclosure_abnormal__v701

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 9.01: Reg FD only; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -226% / 12% / -41% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.02 |
| residual Sharpe after momentum and reversal | 0.33 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | -0.00 |
| rank IC x 100 | 0.11 | 0.08 |
| IC t-stat | 2.71 | 1.79 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.08 |
| Sharpe, gross, best-net half-life | 0.36 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.33** | 0.05 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.26 | 0.23 | 0.04 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | 0.15 | 0.00 | -0.03 | -0.10 | 0.21 | 0.04 | 0.19 | -0.00 | -0.12 | -0.23 | -0.20 | -0.28 | 0.14 | 0.16 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.26 | -0.62% | 0.61% | 4.8% |
| 2 | -0.62 | 0.17 | -0.56% | 0.47% | 3.7% |
| 5 | -0.60 | 0.13 | -0.54% | 0.42% | 3.3% |
| 10 | -0.52 | 0.17 | -0.48% | 0.38% | 3.0% |
| 20 | -0.39 | 0.25 | -0.37% | 0.35% | 2.8% |
| 40 | -0.27 | 0.31 | -0.26% | 0.32% | 2.5% |
| 60 | -0.19 | 0.36 | -0.19% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.07 | 0.07 | 0.06 | 0.08 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.73 | 0.14 | 0.62 | -0.37 | 0.73 | 0.14 |
| 2013 | 0.16 | -1.06 | -1.72 | -1.79 | -2.90 | -1.06 | -1.72 |
| 2014 | 0.25 | 0.93 | 0.32 | 0.93 | -0.14 | 0.93 | 0.32 |
| 2015 | 0.07 | 0.91 | 0.28 | 0.23 | -0.84 | 0.91 | 0.28 |
| 2016 | 0.02 | -0.84 | -1.40 | -0.87 | -1.78 | -0.84 | -1.40 |
| 2017 | 0.09 | -0.04 | -0.63 | 0.39 | -0.57 | -0.04 | -0.63 |
| 2018 | 0.19 | 1.16 | 0.61 | 2.00 | 1.06 | 1.16 | 0.61 |
| 2019 | 0.01 | 0.98 | 0.43 | 0.06 | -0.91 | 0.98 | 0.43 |
| 2020 | 0.13 | 1.35 | 0.89 | 1.36 | 0.51 | 1.35 | 0.89 |
| 2021 | 0.05 | -0.93 | -1.41 | -0.56 | -1.35 | -0.93 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -226% of the gross P&L (12% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.30% against 0.36%).
- Against the market: long side 0.23% a year (Sharpe 0.42), short side 0.12% (Sharpe 0.14; positive = its names lagged the market); long share 67%. Raw: long 8.10%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.31% | 0.48 | 0.33 |
| mid | 1% | 0.00% | 0.01 | 0.33 |
| high | 12% | 0.04% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.040% | -11.1% | 565 |
| SEDG@2015-03-26 | SEDG | -0.039% | -10.8% | 1449 |
| SPWRA@2008-09-30 | SPWR | 0.038% | 10.5% | 2331 |
| BWS@2004-01-02 | CAL | -0.036% | -10.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.035% | -9.7% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.033% | -9.2% | 1471 |
| AMC@2013-12-18 | AMC | -0.032% | -9.0% | 1491 |
| OMI@2004-01-02 | OMI | 0.031% | 8.6% | 2367 |
| HA@2004-01-02 | HA | -0.028% | -7.9% | 2370 |
| AVII@2004-01-02 | SRPT | 0.028% | 7.8% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00166 | 199.7% | 0.3311% | 9.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00203 | 95.2% | -0.1934% | -5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1585% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1524% | -4.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1512% | 4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00047 | 295.4% | 0.1376% | 3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1196% | -3.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00123 | 95.9% | -0.1176% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00064 | 170.8% | -0.1093% | -3.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00150 | 72.7% | -0.1089% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -144% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.27% against 0.24%).
- Against the market: long side 0.07% a year (Sharpe 0.09), short side 0.17% (Sharpe 0.20; positive = its names lagged the market); long share 28%. Raw: long 7.93%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.05% | 0.09 | 0.32 |
| mid | 63% | 0.15% | 0.23 | 0.33 |
| high | 15% | 0.04% | 0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | -0.034% | -14.2% | 1449 |
| ABFS@2004-01-02 | ARCB | 0.034% | 14.1% | 2517 |
| ENDP@2004-01-02 | ENDP | -0.033% | -13.7% | 1948 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 13.7% | 2331 |
| HA@2004-01-02 | HA | -0.031% | -12.9% | 2370 |
| LINTA@2006-05-10 | QRTEA | 0.030% | 12.5% | 2497 |
| OMI@2004-01-02 | OMI | 0.030% | 12.4% | 2367 |
| HEES@2006-01-31 | HEES | -0.028% | -11.9% | 2412 |
| AVII@2004-01-02 | SRPT | 0.028% | 11.7% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.027% | -11.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00113 | 199.7% | 0.2266% | 9.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1462% | -6.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1330% | 5.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00105 | 124.5% | -0.1306% | -5.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1281% | -5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00066 | 172.2% | -0.1132% | -4.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00106 | 97.6% | -0.1030% | -4.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00113 | 87.0% | -0.0981% | -4.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00126 | 77.5% | -0.0974% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00033 | 295.4% | 0.0968% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.16 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **31,404**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
