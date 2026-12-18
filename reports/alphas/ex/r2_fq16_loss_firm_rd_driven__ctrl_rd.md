# r2_fq16_loss_firm_rd_driven__ctrl_rd

Control: R&D / average assets among loss firms (R&D intensity alone).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.73 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 15% / -0% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 3.54% |
| daily turnover | 4.3% |
| cost-model cost a year | 3.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / 2.12% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.60 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.68 | 0.59 |
| residual Sharpe after momentum and reversal | 0.60 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.57 |
| rank IC x 100 | 0.27 | 0.15 |
| IC t-stat | 1.24 | 0.61 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.77 |
| Sharpe, gross, best-net half-life | 0.69 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.50 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.60** | 0.47 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.68 | 0.59 | 0.48 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.19 | -0.00 | -0.05 | 0.03 | 0.30 | 0.01 | 0.31 | -0.03 | -0.27 | -0.36 | -0.30 | -0.30 | 0.25 | 0.27 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.68 | 3.43% | 0.60% | 4.8% |
| 2 | 0.56 | 0.69 | 3.54% | 0.54% | 4.3% |
| 5 | 0.55 | 0.67 | 3.45% | 0.52% | 4.2% |
| 10 | 0.53 | 0.65 | 3.29% | 0.51% | 4.0% |
| 20 | 0.53 | 0.65 | 3.26% | 0.50% | 4.0% |
| 40 | 0.52 | 0.65 | 3.20% | 0.49% | 3.9% |
| 60 | 0.47 | 0.59 | 2.82% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.28 | 0.28 | 0.26 | 0.29 | 0.28 | 0.25 | 0.23 | 0.24 | 0.21 | 0.23 | 0.21 | 0.22 | 0.20 | 0.20 | 0.19 | 0.17 | 0.15 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.90 | 1.35 | 1.21 | 1.27 | 1.12 | 1.35 | 1.21 |
| 2013 | -0.60 | 1.31 | 1.16 | 1.24 | 1.07 | 1.31 | 1.16 |
| 2014 | 0.13 | 0.22 | 0.09 | 0.16 | 0.01 | 0.22 | 0.09 |
| 2015 | 0.74 | 1.92 | 1.79 | 1.91 | 1.78 | 1.92 | 1.79 |
| 2016 | -1.20 | -2.58 | -2.69 | -2.59 | -2.70 | -2.58 | -2.69 |
| 2017 | 0.63 | 0.81 | 0.70 | 0.76 | 0.64 | 0.81 | 0.70 |
| 2018 | 0.54 | 0.92 | 0.79 | 0.89 | 0.75 | 0.92 | 0.79 |
| 2019 | 0.56 | 1.45 | 1.31 | 1.53 | 1.38 | 1.45 | 1.31 |
| 2020 | 0.74 | 2.20 | 2.09 | 2.31 | 2.19 | 2.20 | 2.09 |
| 2021 | 0.37 | -0.63 | -0.76 | -0.63 | -0.78 | -0.63 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: 18% of the gross P&L (15% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 4.32% against 4.33%).
- Against the market: long side 2.16% a year (Sharpe 0.26), short side 2.12% (Sharpe 0.32; positive = its names lagged the market); long share 50%. Raw: long 10.01%, short -5.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.14% | 0.30 | 0.41 |
| mid | 20% | 0.86% | 0.24 | 0.37 |
| high | 54% | 2.33% | 0.80 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.368% | 8.5% | 2517 |
| FOLD@2007-05-31 | FOLD | -0.349% | -8.1% | 1783 |
| TSRO@2012-06-28 |  | -0.338% | -7.8% | 1407 |
| DXCM@2005-04-14 | DXCM | 0.325% | 7.5% | 2010 |
| REGN@2004-01-02 | REGN | 0.312% | 7.2% | 145 |
| ONCE@2015-01-30 |  | -0.299% | -6.9% | 951 |
| TSLA@2010-06-29 | TSLA | 0.279% | 6.5% | 1726 |
| AMED@2004-01-02 | AMED | -0.270% | -6.2% | 919 |
| ARWR@2004-09-03 | ARWR | -0.269% | -6.2% | 1102 |
| TIVO@2004-01-02 | TIVO | 0.227% | 5.2% | 240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01286 | 145.0% | -1.8645% | -4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.01053 | 168.1% | 1.7695% | 4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01430 | 120.1% | -1.7169% | -4.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02626 | 54.5% | -1.4300% | -3.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01390 | 97.6% | -1.3574% | -3.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01249 | 108.0% | -1.3488% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00547 | 230.9% | 1.2634% | 2.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03170 | 39.7% | 1.2597% | 2.9% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01561 | 74.1% | -1.1575% | -2.7% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.02228 | 51.3% | -1.1420% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 15% of the gross P&L (15% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 4.24% against 4.28%).
- Against the market: long side 2.23% a year (Sharpe 0.27), short side 2.01% (Sharpe 0.30; positive = its names lagged the market); long share 53%. Raw: long 10.08%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.11% | 0.29 | 0.41 |
| mid | 22% | 0.93% | 0.26 | 0.37 |
| high | 52% | 2.24% | 0.77 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.373% | 8.7% | 2514 |
| FOLD@2007-05-31 | FOLD | -0.355% | -8.3% | 1783 |
| TSRO@2012-06-28 |  | -0.340% | -8.0% | 1407 |
| REGN@2004-01-02 | REGN | 0.332% | 7.8% | 137 |
| DXCM@2005-04-14 | DXCM | 0.329% | 7.7% | 2006 |
| ONCE@2015-01-30 |  | -0.313% | -7.3% | 947 |
| TSLA@2010-06-29 | TSLA | 0.291% | 6.8% | 1710 |
| ARWR@2004-09-03 | ARWR | -0.273% | -6.4% | 1094 |
| AMED@2004-01-02 | AMED | -0.268% | -6.3% | 907 |
| TIVO@2004-01-02 | TIVO | 0.242% | 5.6% | 228 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01298 | 145.0% | -1.8814% | -4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.01052 | 168.1% | 1.7689% | 4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01438 | 120.1% | -1.7265% | -4.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02635 | 54.5% | -1.4351% | -3.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01251 | 108.0% | -1.3507% | -3.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01355 | 97.6% | -1.3224% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00552 | 230.9% | 1.2752% | 3.0% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.03177 | 39.7% | 1.2625% | 3.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01584 | 74.1% | -1.1742% | -2.7% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.02208 | 51.3% | -1.1317% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.37 | 1.18 |

## Trials

Trials in this window, every evaluation counted: **29,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
