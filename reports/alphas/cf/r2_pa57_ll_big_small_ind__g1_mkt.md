# r2_pa57_ll_big_small_ind__g1_mkt

PA57 (ON-t) with gamma = 1: the leaders' residual of t-1 plus overnight / the follower's sd, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.06 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.94 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -2.69 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 34.8% |
| cost-model cost a year | 14.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 1.55% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 61% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.85.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.62 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.58 | -0.08 |
| residual Sharpe after momentum and reversal | 1.06 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.63 |
| rank IC x 100 | 0.26 | 0.00 |
| IC t-stat | 0.58 | 0.01 |
| P&L t-stat, gross, unsmoothed | 0.82 | -0.11 |
| Sharpe, gross, best-net half-life | 0.73 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.17 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.92 | **1.06** | 0.00 | -0.45 | 0.34 |
| unsmoothed (h0) | 0.58 | 0.60 | -0.03 | -0.26 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.15 | -0.05 | -0.08 | 0.13 | -0.08 | 0.09 | 0.34 | -0.18 | 0.13 | 0.11 | 0.06 | 0.00 | 0.02 | -0.11 | 0.17 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.12 | 0.58 | -12.69% | 14.77% | 117.2% |
| 2 | -1.28 | 0.85 | -5.54% | 8.98% | 71.3% |
| 5 | -0.56 | 0.92 | -2.38% | 6.07% | 48.2% |
| 10 | -0.37 | 0.73 | -1.57% | 4.38% | 34.8% |
| 20 | -0.45 | 0.36 | -1.87% | 3.10% | 24.6% |
| 40 | -0.39 | 0.21 | -1.55% | 2.15% | 17.1% |
| 60 | -0.39 | 0.13 | -1.52% | 1.77% | 14.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.00 | 0.40 | -0.09 | 0.35 | 0.32 | -0.43 | 0.38 | 0.32 | 0.13 | -0.22 | 0.39 | 0.51 | -0.55 | -0.99 | -0.45 | -0.10 | 0.76 | 0.26 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | -0.03 | -1.37 | 0.33 | -3.32 | -0.48 | -1.46 |
| 2023 | 0.55 | 2.12 | 0.45 | 0.83 | -2.92 | 2.30 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.92

- Top 1% of name-days: -9% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.98% against 3.95%).
- Against the market: long side 1.93% a year (Sharpe 0.66), short side 2.04% (Sharpe 0.75; positive = its names lagged the market); long share 49%. Raw: long 2.83%, short 1.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 2.12% | 0.92 | 0.47 |
| mid | 46% | 1.83% | 0.88 | 0.44 |
| high | -0% | -0.00% | -0.00 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.183% | 4.6% | 69 |
| RXDX@2021-03-12 | RXDX | 0.138% | 3.5% | 87 |
| TREE@2008-08-21 | TREE | 0.123% | 3.1% | 501 |
| KWR@2004-01-02 | KWR | -0.123% | -3.1% | 501 |
| SPAR@2004-01-02 | SHYF | -0.120% | -3.0% | 501 |
| ARRY@2020-10-15 | ARRY | -0.118% | -3.0% | 195 |
| BBIO@2019-06-27 | BBIO | -0.114% | -2.9% | 452 |
| EGLE@2005-06-23 | EGLE | 0.109% | 2.8% | 417 |
| SITM@2019-11-21 | SITM | 0.099% | 2.5% | 464 |
| SLM@2004-01-02 | SLM | 0.097% | 2.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00261 | 135.8% | 0.3546% | 4.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00108 | 165.7% | 0.1792% | 2.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00216 | -67.2% | -0.1450% | -1.8% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00138 | 92.9% | 0.1281% | 1.6% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | 0.00379 | 32.0% | 0.1210% | 1.5% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00170 | 66.5% | -0.1132% | -1.4% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00126 | 87.8% | 0.1107% | 1.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00145 | -74.6% | -0.1085% | -1.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00050 | 198.9% | -0.1002% | -1.3% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.00220 | -44.7% | -0.0984% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: -32% of the gross P&L (9% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.72% against 2.33%).
- Against the market: long side 1.09% a year (Sharpe 0.41), short side 1.25% (Sharpe 0.49; positive = its names lagged the market); long share 47%. Raw: long 2.01%, short 0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.04% | 0.47 | 0.48 |
| mid | 59% | 1.37% | 0.70 | 0.43 |
| high | -4% | -0.08% | -0.13 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JELD@2017-01-27 | JELD | -0.137% | -5.9% | 501 |
| CRMT@2004-01-02 | CRMT | -0.118% | -5.1% | 501 |
| EVA@2015-04-29 | EVA | -0.103% | -4.4% | 207 |
| SITM@2019-11-21 | SITM | 0.102% | 4.4% | 464 |
| UAG@2004-01-02 | PAG | -0.102% | -4.4% | 501 |
| LPRO@2020-06-11 | LPRO | 0.100% | 4.3% | 501 |
| ABFS@2004-01-02 | ARCB | -0.095% | -4.1% | 501 |
| KOP@2006-02-01 | KOP | -0.093% | -4.0% | 501 |
| DOOR@2013-09-09 | DOOR | -0.090% | -3.9% | 501 |
| SAH@2004-01-02 | SAH | -0.088% | -3.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00053 | 268.1% | -0.1428% | -3.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00082 | 124.8% | -0.1022% | -2.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00150 | -67.2% | -0.1008% | -2.2% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00189 | 52.6% | 0.0996% | 2.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00104 | 93.9% | -0.0976% | -2.1% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00116 | 81.8% | -0.0946% | -2.0% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00093 | 99.7% | -0.0930% | -2.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.00139 | 66.5% | -0.0922% | -2.0% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00227 | 39.1% | -0.0886% | -1.9% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | 0.00180 | -46.5% | -0.0837% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.55 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **6,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
