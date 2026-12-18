# r2_fl31_voluntary_disclosure_abnormal__quiet_w126

FL31 abnormal voluntary disclosure: min(V - base, 0) / sqrt(base + 1) (the going-quiet side only), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 126.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.08 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -270% / 12% / -56% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 54% |
| event IC (scored names only), mean / t-stat | 0.0030 / 4.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.05 |
| residual Sharpe after momentum and reversal | 0.08 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | -0.00 |
| rank IC x 100 | 0.05 | -0.02 |
| IC t-stat | 1.15 | -0.42 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.15 |
| Sharpe, gross, best-net half-life | 0.22 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.08** | 0.08 | 0.01 | 0.11 |
| unsmoothed (h0) | 0.06 | -0.04 | 0.06 | -0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | 0.22 | 0.00 | -0.02 | -0.02 | 0.30 | -0.08 | 0.24 | -0.03 | -0.20 | -0.24 | -0.20 | -0.29 | 0.21 | 0.21 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.06 | -0.74% | 0.54% | 4.3% |
| 2 | -0.68 | 0.06 | -0.62% | 0.42% | 3.4% |
| 5 | -0.66 | 0.01 | -0.62% | 0.38% | 3.0% |
| 10 | -0.61 | 0.01 | -0.59% | 0.35% | 2.8% |
| 20 | -0.52 | 0.05 | -0.52% | 0.32% | 2.6% |
| 40 | -0.38 | 0.14 | -0.41% | 0.30% | 2.4% |
| 60 | -0.26 | 0.22 | -0.29% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.06 | 0.07 | 0.06 | 0.05 | 0.05 | 0.03 | 0.03 | 0.01 | 0.01 | 0.02 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 | 0.03 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.03 | -0.54 | 0.38 | -0.61 | 0.03 | -0.54 |
| 2013 | 0.04 | 0.78 | 0.17 | -0.78 | -1.88 | 0.78 | 0.17 |
| 2014 | 0.22 | 0.33 | -0.25 | 0.36 | -0.66 | 0.33 | -0.25 |
| 2015 | -0.02 | 0.08 | -0.44 | -0.37 | -1.29 | 0.08 | -0.44 |
| 2016 | -0.15 | -1.34 | -1.85 | -1.49 | -2.36 | -1.34 | -1.85 |
| 2017 | -0.10 | 0.05 | -0.51 | -0.60 | -1.55 | 0.05 | -0.51 |
| 2018 | 0.20 | 1.20 | 0.69 | 1.60 | 0.72 | 1.20 | 0.69 |
| 2019 | 0.10 | 1.19 | 0.70 | 0.49 | -0.38 | 1.19 | 0.70 |
| 2020 | 0.01 | 0.65 | 0.27 | 1.38 | 0.64 | 0.65 | 0.27 |
| 2021 | 0.02 | -0.70 | -1.14 | -0.80 | -1.53 | -0.70 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -270% of the gross P&L (12% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.26% against 0.25%).
- Against the market: long side 0.14% a year (Sharpe 0.23), short side 0.11% (Sharpe 0.15; positive = its names lagged the market); long share 57%. Raw: long 8.00%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.12% | 0.17 | 0.33 |
| mid | 25% | 0.06% | 0.08 | 0.34 |
| high | 28% | 0.07% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -37.0% | 2285 |
| STRP@2013-08-01 |  | -0.036% | -14.5% | 565 |
| BWS@2004-01-02 | CAL | -0.034% | -13.5% | 2517 |
| WTW@2004-01-02 | WW | -0.033% | -13.1% | 2411 |
| TDW@2004-01-02 | TDW | 0.028% | 11.2% | 1465 |
| NVDA@2004-01-02 | NVDA | 0.028% | 11.2% | 2517 |
| PLT@2004-01-02 | POLY | -0.027% | -11.0% | 2517 |
| CLF@2004-01-02 | CLF | 0.027% | 10.9% | 2223 |
| AMHC@2004-01-02 | TVTY | -0.027% | -10.9% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.026% | 10.6% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2400% | 9.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2379% | 9.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1962% | -7.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00134 | 145.0% | -0.1938% | -7.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1880% | -7.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00147 | 103.9% | -0.1531% | -6.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1424% | -5.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00070 | 199.7% | 0.1395% | 5.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00145 | 92.7% | -0.1341% | -5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1324% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -1424% of the gross P&L (11% of the absolute contributions); top 10 names: -524%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.05% against 0.05%).
- Against the market: long side 0.01% a year (Sharpe 0.02), short side 0.06% (Sharpe 0.09; positive = its names lagged the market); long share 12%. Raw: long 7.86%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.04% | 0.07 | 0.33 |
| mid | -264% | -0.13% | -0.18 | 0.33 |
| high | 289% | 0.15% | 0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -129.7% | 2285 |
| BWS@2004-01-02 | CAL | -0.036% | -70.7% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.031% | -60.8% | 1579 |
| OSTK@2004-01-02 | OSTK | -0.031% | -59.8% | 2181 |
| AMC@2013-12-18 | AMC | -0.028% | -54.0% | 1491 |
| RCII@2004-01-02 | RCII | -0.027% | -53.6% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.025% | -48.7% | 2223 |
| TLRY@2018-07-19 | TLRY | -0.025% | -48.1% | 588 |
| OLG@2004-01-02 | BRS | 0.024% | 47.1% | 1742 |
| WMS@2014-07-25 | WMS | -0.023% | -45.9% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1674% | 32.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1639% | 32.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1615% | -31.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1544% | -30.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1501% | -29.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00087 | 172.2% | -0.1490% | -29.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1224% | -23.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00062 | 193.5% | 0.1198% | 23.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1165% | -22.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00114 | 95.2% | -0.1084% | -21.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.07 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **32,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
