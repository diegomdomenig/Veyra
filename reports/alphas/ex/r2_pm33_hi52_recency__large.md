# r2_pm33_hi52_recency__large

Recency, more liquid half of the universe only (contrast to __small).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.16 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.36 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0075 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.88% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.19 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.15 |
| residual Sharpe after momentum and reversal | 0.16 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.20 |
| rank IC x 100 | 0.51 | 0.56 |
| IC t-stat | 3.69 | 3.23 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.46 |
| Sharpe, gross, best-net half-life | 0.38 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.39 | **0.16** | 0.75 | -0.03 | 0.84 |
| unsmoothed (h0) | 0.34 | 0.09 | 0.70 | -0.05 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.16 | 0.02 | -0.06 | -0.01 | 0.86 | -0.04 | 0.43 | 0.17 | -0.37 | -0.35 | -0.29 | -0.26 | 0.30 | 0.81 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.34 | -0.32% | 1.26% | 10.0% |
| 2 | 0.07 | 0.35 | 0.25% | 0.73% | 5.8% |
| 5 | 0.15 | 0.38 | 0.54% | 0.56% | 4.5% |
| 10 | 0.19 | 0.39 | 0.71% | 0.47% | 3.7% |
| 20 | 0.21 | 0.38 | 0.78% | 0.39% | 3.1% |
| 40 | 0.21 | 0.36 | 0.80% | 0.34% | 2.7% |
| 60 | 0.23 | 0.38 | 0.88% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.51 | 0.50 | 0.50 | 0.51 | 0.52 | 0.53 | 0.54 | 0.54 | 0.55 | 0.55 | 0.56 | 0.58 | 0.58 | 0.58 | 0.58 | 0.59 | 0.56 | 0.55 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 0.65 | 0.41 | 0.56 | 0.10 | 0.61 | 0.42 |
| 2013 | 0.45 | 0.26 | -0.06 | 0.32 | -0.60 | 0.26 | 0.05 |
| 2014 | 0.35 | 0.30 | -0.03 | 0.76 | -0.00 | 0.42 | 0.18 |
| 2015 | 1.21 | 1.41 | 1.24 | 1.40 | 1.05 | 1.47 | 1.33 |
| 2016 | -0.12 | -0.70 | -0.93 | -0.55 | -1.04 | -1.30 | -1.46 |
| 2017 | 0.31 | 0.72 | 0.46 | 0.42 | -0.23 | 1.24 | 1.06 |
| 2018 | 0.58 | 0.46 | 0.25 | 0.46 | 0.04 | 0.36 | 0.21 |
| 2019 | 0.40 | -0.24 | -0.41 | -0.32 | -0.68 | -0.23 | -0.36 |
| 2020 | 0.72 | 0.32 | 0.20 | 0.27 | 0.05 | 0.62 | 0.51 |
| 2021 | 0.69 | 0.81 | 0.62 | 0.42 | -0.03 | 0.44 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.39

- Top 1% of name-days: -21% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.31% against 1.43%).
- Against the market: long side 0.86% a year (Sharpe 0.29), short side 0.59% (Sharpe 0.27; positive = its names lagged the market); long share 59%. Raw: long 8.70%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.40 | 0.00 |
| mid | 19% | 0.28% | 0.19 | 0.35 |
| high | 82% | 1.17% | 0.44 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.053% | -3.7% | 2517 |
| ABX@2004-01-02 | GOLD | 0.049% | 3.4% | 2517 |
| ARIA@2004-01-02 |  | 0.048% | 3.4% | 1256 |
| ACAD@2004-05-27 | ACAD | 0.043% | 3.0% | 2197 |
| CCw@2015-06-19 | CC | 0.042% | 3.0% | 1384 |
| TCK@2006-06-29 | TECK | 0.042% | 3.0% | 2432 |
| FSLR@2006-11-17 | FSLR | -0.042% | -3.0% | 2517 |
| BYD@2004-01-02 | BYD | 0.041% | 2.9% | 2188 |
| NVDA@2004-01-02 | NVDA | 0.041% | 2.9% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.041% | 2.9% | 1358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00152 | 199.7% | 0.3032% | 2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00249 | 98.0% | 0.2436% | 1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00155 | 140.1% | 0.2168% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00289 | 68.6% | 0.1982% | 1.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00261 | 71.9% | -0.1876% | -1.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00229 | 81.6% | 0.1868% | 1.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00246 | 63.2% | 0.1554% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00115 | 134.8% | 0.1552% | 1.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00234 | -66.0% | 0.1545% | 1.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00218 | 70.0% | 0.1524% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -28% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.05% against 1.19%).
- Against the market: long side 0.73% a year (Sharpe 0.24), short side 0.47% (Sharpe 0.22; positive = its names lagged the market); long share 61%. Raw: long 8.59%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 25% | 0.30% | 0.20 | 0.34 |
| high | 75% | 0.89% | 0.35 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCK@2006-06-29 | TECK | 0.052% | 4.4% | 2432 |
| ABX@2004-01-02 | GOLD | 0.045% | 3.8% | 2517 |
| X@2004-01-02 | X | -0.042% | -3.5% | 2517 |
| VRX@2004-01-02 | BHC | -0.042% | -3.5% | 2517 |
| ARIA@2004-01-02 |  | 0.039% | 3.3% | 1117 |
| CCw@2015-06-19 | CC | 0.039% | 3.3% | 1023 |
| BYD@2004-01-02 | BYD | 0.038% | 3.2% | 1472 |
| IMMU@2004-01-02 |  | 0.038% | 3.2% | 736 |
| OAS@2010-06-17 | OAS | -0.038% | -3.2% | 1907 |
| ACAD@2004-05-27 | ACAD | 0.035% | 3.0% | 2006 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00265 | 199.7% | 0.5288% | 4.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00191 | 140.1% | 0.2679% | 2.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00356 | 70.5% | 0.2511% | 2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00238 | 98.0% | 0.2331% | 2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00297 | 68.6% | 0.2038% | 1.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00319 | 61.9% | 0.1977% | 1.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00263 | 70.0% | 0.1841% | 1.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00250 | 71.9% | -0.1795% | -1.5% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00274 | 63.2% | 0.1735% | 1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00163 | 97.6% | -0.1591% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.38 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **28,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
