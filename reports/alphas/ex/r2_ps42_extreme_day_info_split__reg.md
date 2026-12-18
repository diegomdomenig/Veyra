# r2_ps42_extreme_day_info_split__reg

Catalogue main with the 09:30-15:30 dollar volume against the same window on earlier sessions (no closing auction, no extended hours).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.07 |
| residual Sharpe after momentum and reversal | -0.09 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.55 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.27 | 1.47 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.20 |
| Sharpe, gross, best-net half-life | 0.34 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **-0.09** | 0.10 | 0.22 | 0.24 |
| unsmoothed (h0) | -0.04 | -0.32 | 0.13 | 0.47 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.12 | 0.06 | -0.09 | 0.04 | 0.18 | 0.25 | -0.42 | 0.15 | 0.03 | -0.07 | 0.03 | 0.10 | 0.04 | 0.12 | 0.31 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | -0.04 | -9.29% | 8.80% | 69.8% |
| 2 | -1.27 | -0.16 | -5.32% | 4.38% | 34.8% |
| 5 | -0.95 | -0.06 | -2.92% | 2.49% | 19.8% |
| 10 | -0.67 | 0.04 | -1.65% | 1.50% | 11.9% |
| 20 | -0.34 | 0.20 | -0.74% | 0.92% | 7.3% |
| 40 | -0.13 | 0.31 | -0.26% | 0.62% | 4.9% |
| 60 | -0.06 | 0.34 | -0.11% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.07 | 0.07 | 0.08 | 0.11 | 0.08 | 0.11 | 0.08 | 0.04 | 0.05 | 0.07 | 0.04 | 0.06 | 0.07 | 0.02 | -0.03 | -0.05 | -0.04 | -0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.66 | 0.00 | -1.50 | -3.70 | 0.66 | 0.00 |
| 2013 | 0.01 | -0.59 | -1.33 | 1.32 | -1.26 | -0.59 | -1.33 |
| 2014 | -0.06 | -1.27 | -1.84 | 0.20 | -1.75 | -1.27 | -1.84 |
| 2015 | 0.24 | 0.66 | 0.10 | -0.62 | -2.59 | 0.66 | 0.10 |
| 2016 | -0.05 | -0.25 | -0.83 | 0.70 | -0.74 | -0.25 | -0.83 |
| 2017 | -0.07 | 1.35 | 0.82 | -0.68 | -2.34 | 1.35 | 0.82 |
| 2018 | 0.18 | 0.75 | 0.18 | -0.65 | -2.58 | 0.75 | 0.18 |
| 2019 | 0.01 | -0.28 | -0.80 | -0.82 | -2.52 | -0.28 | -0.80 |
| 2020 | 0.40 | 0.61 | 0.41 | 1.51 | 0.62 | 0.61 | 0.41 |
| 2021 | 0.46 | 1.30 | 0.88 | -0.76 | -1.80 | 1.30 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -53% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.76% against 0.66%).
- Against the market: long side 0.69% a year (Sharpe 0.58), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.54%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.03% | -0.03 | 0.33 |
| mid | 55% | 0.36% | 0.36 | 0.34 |
| high | 50% | 0.33% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BNFT@2013-09-18 | BNFT | 0.045% | 6.8% | 1423 |
| HIBB@2004-01-02 | HIBB | 0.040% | 6.1% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.040% | 6.0% | 1495 |
| ITMN@2004-01-02 |  | -0.037% | -5.5% | 691 |
| WFR@2004-01-02 | SUNE | -0.037% | -5.5% | 619 |
| GME@2004-01-02 | GME | -0.034% | -5.1% | 2235 |
| AVII@2004-01-02 | SRPT | -0.032% | -4.8% | 2249 |
| SGMS@2004-01-02 | SGMS | -0.031% | -4.7% | 2517 |
| TROX@2012-06-18 | TROX | -0.031% | -4.7% | 1466 |
| TDSC@2004-01-02 | DDD | 0.029% | 4.3% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00188 | 170.8% | -0.3209% | -4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00230 | 134.8% | -0.3100% | -4.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00267 | 78.6% | -0.2097% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00178 | 92.7% | -0.1653% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1590% | -2.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00201 | 74.6% | -0.1500% | -2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00122 | 120.1% | -0.1467% | -2.2% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00256 | 57.1% | 0.1461% | 2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00213 | 67.9% | -0.1444% | -2.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00155 | 92.8% | -0.1434% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 413% of the gross P&L (17% of the absolute contributions); top 10 names: 450%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.46% against -0.25%).
- Against the market: long side -0.89% a year (Sharpe -0.19), short side 0.61% (Sharpe 0.13; positive = its names lagged the market); long share 326%. Raw: long 6.75%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.02% | 0.00 | 0.33 |
| mid | 157% | -0.39% | -0.11 | 0.34 |
| high | -50% | 0.13% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.695% | 279.4% | 146 |
| PBYI@2012-10-19 | PBYI | -0.326% | 131.3% | 186 |
| PRVB@2018-07-24 | PRVB | -0.316% | 127.3% | 26 |
| NVAX@2004-01-02 | NVAX | 0.272% | -109.6% | 92 |
| ARCT@2017-11-16 | ARCT | -0.267% | 107.5% | 35 |
| AVII@2004-01-02 | SRPT | 0.241% | -97.1% | 198 |
| MMR@2004-01-02 | MMR | -0.219% | 88.2% | 45 |
| CYRX@2015-07-24 | CYRX | 0.196% | -78.8% | 41 |
| MYOV@2016-10-27 | MYOV | -0.186% | 75.0% | 25 |
| KRYS@2017-09-20 | KRYS | 0.181% | -72.8% | 24 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02615 | 134.8% | -3.5259% | 142.0% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.10053 | -28.7% | -2.8898% | 116.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02649 | 92.7% | -2.4562% | 98.9% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.05076 | 35.6% | -1.8094% | 72.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01976 | 87.0% | -1.7192% | 69.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01342 | 121.7% | 1.6326% | -65.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01567 | 99.8% | -1.5639% | 63.0% |  |
| 2021-01-04 | ARCT@2017-11-16 | ARCT | -0.12283 | 12.7% | -1.5630% | 62.9% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.03953 | -38.4% | -1.5177% | 61.1% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.03551 | 41.6% | -1.4765% | 59.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.10 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **36,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
