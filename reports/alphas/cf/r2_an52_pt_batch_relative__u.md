# r2_an52_pt_batch_relative__u

As main with the upside at issue U = T / P[k-1] - 1 in place of dT, on every item with a valid target (no old target needed): batch = one broker, one session, one 2-digit SIC, at least 4 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.48** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.48 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.37 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 17% / -94% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / -0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.52 |
| best-gross half-life | 40 | 5 |
| Sharpe, gross, unsmoothed | -0.03 | 0.28 |
| residual Sharpe after momentum and reversal | 0.48 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.46 |
| rank IC x 100 | 0.16 | 0.05 |
| IC t-stat | 1.76 | 0.41 |
| P&L t-stat, gross, unsmoothed | -0.05 | 0.49 |
| Sharpe, gross, best-net half-life | 0.48 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.25 |
| best-net half-life | 40 | 10 |
| style R² | 0.11 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.48 | **0.48** | -0.02 | 0.05 | 0.02 |
| unsmoothed (h0) | -0.03 | -0.05 | -0.01 | 0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.11 | 0.03 | -0.00 | -0.17 | -0.04 | -0.08 | -0.18 | -0.01 | 0.03 | -0.07 | 0.12 | 0.10 | 0.15 | 0.03 | 0.11 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.03 | -1.77% | 1.45% | 11.5% |
| 2 | -0.29 | 0.32 | -0.63% | 1.07% | 8.5% |
| 5 | -0.06 | 0.47 | -0.14% | 0.86% | 6.8% |
| 10 | 0.01 | 0.48 | 0.02% | 0.69% | 5.4% |
| 20 | 0.06 | 0.48 | 0.12% | 0.53% | 4.2% |
| 40 | 0.11 | 0.48 | 0.19% | 0.43% | 3.4% |
| 60 | 0.06 | 0.41 | 0.10% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.20 | 0.20 | 0.22 | 0.23 | 0.17 | 0.15 | 0.14 | 0.13 | 0.15 | 0.21 | 0.19 | 0.17 | 0.21 | 0.21 | 0.21 | 0.19 | 0.19 | 0.23 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 0.39 | 0.02 | 0.42 | -0.30 | 0.39 | 0.02 |
| 2023 | 0.19 | 0.60 | 0.20 | -0.55 | -1.35 | 0.60 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.48

- Top 1% of name-days: -117% of the gross P&L (17% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.64% against 0.87%).
- Against the market: long side 1.59% a year (Sharpe 0.71), short side -0.73% (Sharpe -0.39; positive = its names lagged the market); long share 185%. Raw: long 2.50%, short -1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.33% | -0.40 | 0.16 |
| mid | 63% | 0.55% | 0.49 | 0.30 |
| high | 76% | 0.66% | 0.43 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | -0.380% | -43.7% | 501 |
| BAND@2017-11-10 | BAND | -0.298% | -34.3% | 501 |
| SNAP@2017-03-02 | SNAP | -0.224% | -25.7% | 501 |
| CLR@2007-05-15 |  | -0.202% | -23.3% | 231 |
| TWLO@2016-06-23 | TWLO | -0.201% | -23.1% | 501 |
| APA@2004-01-02 | APA | 0.182% | 21.0% | 501 |
| OXY@2004-01-02 | OXY | 0.174% | 20.0% | 501 |
| LYFT@2019-03-29 | LYFT | -0.149% | -17.1% | 501 |
| ETSY@2015-04-16 | ETSY | 0.142% | 16.3% | 501 |
| SPWRA@2008-09-30 | SPWR | 0.139% | 16.1% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-24 | BAND@2017-11-10 | BAND | 0.00582 | -32.1% | -0.1868% | -10.8% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00275 | 65.7% | 0.1810% | 10.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00152 | 118.4% | 0.1801% | 10.4% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00268 | -60.4% | 0.1619% | 9.4% |  |
| 2023-02-10 | LYFT@2019-03-29 | LYFT | 0.00408 | -36.4% | -0.1486% | -8.6% |  |
| 2022-11-10 | RNG@2013-09-27 | RNG | 0.00487 | 30.1% | 0.1467% | 8.5% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00266 | -55.0% | 0.1460% | 8.5% |  |
| 2022-05-12 | APP@2021-04-15 | APP | 0.00419 | 34.7% | 0.1452% | 8.4% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00168 | 81.7% | 0.1373% | 7.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00098 | 135.8% | 0.1330% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1917% of the gross P&L (14% of the absolute contributions); top 10 names: 782%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.19% against -0.07%).
- Against the market: long side 3.51% a year (Sharpe 1.15), short side -3.59% (Sharpe -1.43; positive = its names lagged the market); long share -4625%. Raw: long 4.44%, short -4.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | -0.02% | -0.02 | 0.15 |
| mid | -624% | 0.43% | 0.30 | 0.30 |
| high | 699% | -0.49% | -0.29 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | -0.305% | 438.3% | 489 |
| SI@2019-11-07 | SI | 0.294% | -422.3% | 159 |
| COUP@2016-10-06 | COUP | -0.283% | 407.0% | 259 |
| SQ@2015-11-19 | SQ | 0.275% | -395.3% | 494 |
| BAND@2017-11-10 | BAND | -0.265% | 381.6% | 453 |
| SNAP@2017-03-02 | SNAP | -0.265% | 381.1% | 409 |
| ENPH@2012-03-30 | ENPH | -0.261% | 375.7% | 445 |
| TPTX@2019-04-17 | TPTX | 0.250% | -360.2% | 93 |
| AR@2013-10-10 | AR | 0.236% | -339.9% | 474 |
| NBR@2004-01-02 | NBR | -0.220% | 316.1% | 362 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00373 | 118.4% | 0.4417% | -319.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00571 | 60.7% | 0.3466% | -250.8% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00716 | -45.7% | -0.3271% | 236.7% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00450 | -53.6% | -0.2411% | 174.4% |  |
| 2023-01-05 | SI@2019-11-07 | SI | 0.00563 | -42.7% | -0.2407% | 174.2% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00232 | 97.0% | -0.2255% | 163.2% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00393 | -56.7% | -0.2230% | 161.4% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00465 | 46.5% | -0.2160% | 156.3% |  |
| 2022-05-12 | APP@2021-04-15 | APP | 0.00606 | 34.7% | 0.2100% | -151.9% |  |
| 2022-03-16 | EPAM@2012-02-08 | EPAM | 0.00804 | 25.2% | 0.2026% | -146.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.15 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **7,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
