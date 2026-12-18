# r2_nw8_soft_news_reversal__softlist_hold21_vsall

As __softlist held flat 21 sessions, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.30 / -0.59 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.38 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 16% / 2% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.31 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.06 | -0.07 |
| residual Sharpe after momentum and reversal | 0.30 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.31 |
| rank IC x 100 | -0.03 | 0.10 |
| IC t-stat | -0.30 | 1.18 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.25 |
| Sharpe, gross, best-net half-life | 0.37 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.23 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.37 | **0.30** | -0.12 | 0.12 | 0.18 |
| unsmoothed (h0) | -0.06 | -0.59 | -0.01 | 0.32 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.19 | -0.09 | -0.03 | 0.04 | 0.06 | -0.30 | -0.25 | -0.05 | -0.22 | 0.09 | 0.22 | 0.20 | 0.15 | -0.03 | 0.23 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | -0.06 | -2.58% | 2.21% | 17.5% |
| 2 | -0.74 | 0.14 | -1.51% | 1.54% | 12.2% |
| 5 | -0.51 | 0.29 | -0.96% | 1.27% | 10.0% |
| 10 | -0.35 | 0.37 | -0.62% | 1.02% | 8.1% |
| 20 | -0.24 | 0.37 | -0.40% | 0.77% | 6.1% |
| 40 | -0.29 | 0.22 | -0.47% | 0.59% | 4.7% |
| 60 | -0.35 | 0.11 | -0.58% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.05 | -0.06 | 0.01 | -0.05 | -0.08 | -0.09 | -0.09 | -0.03 | -0.02 | -0.06 | -0.06 | -0.01 | 0.01 | -0.05 | -0.07 | -0.09 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 1.24 | 0.60 | -0.59 | -2.13 | 1.24 | 0.60 |
| 2013 | -0.39 | 1.21 | 0.48 | 0.49 | -0.99 | 1.21 | 0.48 |
| 2014 | -0.17 | -0.57 | -1.33 | -1.87 | -3.31 | -0.57 | -1.33 |
| 2015 | -0.48 | 0.03 | -0.58 | -1.11 | -2.25 | 0.03 | -0.58 |
| 2016 | -0.03 | 0.83 | 0.17 | 0.88 | -0.39 | 0.83 | 0.17 |
| 2017 | 0.29 | -0.83 | -1.55 | -1.07 | -2.57 | -0.83 | -1.55 |
| 2018 | 0.41 | 0.95 | 0.12 | 0.67 | -1.01 | 0.95 | 0.12 |
| 2019 | 0.13 | 0.09 | -0.61 | -0.84 | -2.29 | 0.09 | -0.61 |
| 2020 | 0.03 | 0.54 | 0.14 | 0.91 | 0.25 | 0.54 | 0.14 |
| 2021 | 0.13 | 0.19 | -0.42 | 0.41 | -0.73 | 0.19 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.37

- Top 1% of name-days: 43% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.61% against 0.62%).
- Against the market: long side -0.15% a year (Sharpe -0.12), short side 0.77% (Sharpe 0.56; positive = its names lagged the market); long share -24%. Raw: long 7.72%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.26% | 0.30 | 0.26 |
| mid | 14% | 0.09% | 0.09 | 0.31 |
| high | 44% | 0.27% | 0.27 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.054% | -8.8% | 2517 |
| ARIA@2004-01-02 |  | 0.054% | 8.7% | 1257 |
| MCP@2010-07-29 | MCP | 0.048% | 7.8% | 524 |
| SINA@2004-01-02 |  | 0.044% | 7.1% | 2327 |
| PLUG@2004-01-02 | PLUG | -0.042% | -6.8% | 442 |
| ESPR@2013-06-26 | ESPR | -0.042% | -6.8% | 1762 |
| GERN@2004-01-02 | GERN | 0.037% | 6.0% | 81 |
| AMED@2004-01-02 | AMED | 0.035% | 5.6% | 2517 |
| STRP@2013-08-01 |  | -0.034% | -5.5% | 565 |
| AR@2013-10-10 | AR | -0.034% | -5.4% | 1467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00220 | 140.1% | 0.3084% | 5.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00263 | 97.6% | 0.2563% | 4.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00356 | -62.9% | 0.2240% | 3.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00256 | -84.5% | 0.2162% | 3.5% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00221 | -91.8% | 0.2026% | 3.3% | yes |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00245 | 78.6% | 0.1924% | 3.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00289 | -66.0% | 0.1906% | 3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00140 | 134.8% | -0.1893% | -3.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00270 | -68.8% | 0.1854% | 3.0% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.00504 | 36.0% | -0.1817% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 705% of the gross P&L (20% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.10% against -0.13%).
- Against the market: long side -0.62% a year (Sharpe -0.36), short side 0.49% (Sharpe 0.30; positive = its names lagged the market); long share 507%. Raw: long 7.24%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 262% | -0.33% | -0.31 | 0.24 |
| mid | -55% | 0.07% | 0.06 | 0.30 |
| high | -107% | 0.14% | 0.11 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.071% | 56.1% | 691 |
| OSTK@2004-01-02 | OSTK | -0.059% | 46.4% | 2181 |
| GPRO@2014-06-26 | GPRO | 0.052% | -41.5% | 1244 |
| WYNN@2004-01-02 | WYNN | -0.050% | 39.9% | 2517 |
| TK@2004-01-02 | TK | -0.049% | 38.5% | 1742 |
| ASPS@2009-08-10 | ASPS | 0.046% | -36.8% | 2223 |
| CLNE@2007-05-25 | CLNE | 0.043% | -34.2% | 1136 |
| ESPR@2013-06-26 | ESPR | -0.043% | 34.2% | 1762 |
| AVII@2004-01-02 | SRPT | -0.042% | 33.2% | 2328 |
| MCP@2010-07-29 | MCP | 0.041% | -32.4% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00347 | 170.8% | -0.5925% | 47.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00167 | 193.5% | -0.3239% | 25.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00371 | -81.2% | -0.3012% | 23.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00243 | 121.7% | 0.2951% | -23.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2892% | 22.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00332 | -84.5% | 0.2807% | -22.2% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00305 | 85.3% | -0.2600% | 20.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00339 | -68.8% | 0.2334% | -18.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00218 | 103.9% | -0.2260% | 17.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00221 | 98.0% | 0.2162% | -17.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **66,537**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
