# r2_fq89_believable_earnings_composite__big

The composite in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.00 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5265% / 12% / -456% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.13 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | -0.13 |
| residual Sharpe after momentum and reversal | 0.22 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | -0.09 |
| rank IC x 100 | 0.09 | 0.16 |
| IC t-stat | 1.41 | 1.78 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.38 |
| Sharpe, gross, best-net half-life | 0.01 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.22** | -0.09 | -0.06 | 0.08 |
| unsmoothed (h0) | -0.03 | 0.18 | -0.09 | -0.07 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.34 | 0.01 | 0.04 | -0.24 | -0.25 | 0.17 | -0.19 | 0.08 | 0.26 | 0.08 | 0.38 | 0.10 | -0.24 | 0.30 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.03 | -0.84% | 0.55% | 4.3% |
| 2 | -0.40 | -0.06 | -0.69% | 0.34% | 2.7% |
| 5 | -0.41 | -0.09 | -0.70% | 0.29% | 2.3% |
| 10 | -0.41 | -0.11 | -0.70% | 0.26% | 2.1% |
| 20 | -0.40 | -0.11 | -0.67% | 0.24% | 1.9% |
| 40 | -0.35 | -0.05 | -0.56% | 0.23% | 1.8% |
| 60 | -0.30 | 0.01 | -0.47% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.07 | 0.09 | 0.08 | 0.09 | 0.09 | 0.09 | 0.08 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -1.26 | -1.61 | -1.08 | -1.67 | -1.26 | -1.61 |
| 2013 | 0.08 | -0.38 | -0.80 | -0.86 | -1.51 | -0.38 | -0.80 |
| 2014 | 0.21 | -0.43 | -0.83 | -0.47 | -1.10 | -0.43 | -0.83 |
| 2015 | 0.15 | 0.28 | -0.05 | 0.53 | 0.02 | 0.28 | -0.05 |
| 2016 | 0.16 | 1.28 | 0.94 | 1.24 | 0.68 | 1.28 | 0.94 |
| 2017 | 0.19 | 0.03 | -0.30 | 0.20 | -0.38 | 0.03 | -0.30 |
| 2018 | 0.06 | -0.05 | -0.38 | 0.10 | -0.40 | -0.05 | -0.38 |
| 2019 | 0.04 | 0.21 | -0.14 | 0.24 | -0.29 | 0.21 | -0.14 |
| 2020 | -0.42 | -1.77 | -2.02 | -2.05 | -2.38 | -1.77 | -2.02 |
| 2021 | 0.56 | 1.93 | 1.71 | 2.20 | 1.84 | 1.93 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -5265% of the gross P&L (12% of the absolute contributions); top 10 names: -456%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.01%).
- Against the market: long side -0.04% a year (Sharpe -0.02), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share -339%. Raw: long 7.83%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1169% | 0.11% | 0.57 | 0.04 |
| mid | 4165% | 0.40% | 0.46 | 0.34 |
| high | -5234% | -0.50% | -0.42 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.123% | -1281.9% | 2478 |
| CDN@2004-01-02 | CDNS | -0.069% | -721.1% | 2517 |
| URI@2004-01-02 | URI | 0.068% | 708.4% | 2491 |
| FTNT@2009-11-18 | FTNT | 0.066% | 692.5% | 2456 |
| UBNT@2011-10-14 | UI | 0.064% | 669.5% | 2111 |
| RHI@2004-01-02 | RHI | 0.060% | 625.3% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.060% | -624.6% | 2517 |
| MXB@2007-11-15 | MSCI | 0.057% | 594.5% | 2517 |
| STZ@2004-01-02 | STZ | -0.054% | -560.7% | 2517 |
| WEN@2004-01-02 | WEN | -0.053% | -557.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00188 | 108.3% | 0.2033% | 212.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00284 | 55.4% | -0.1574% | -164.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00173 | -89.9% | 0.1556% | 162.8% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00237 | 64.9% | 0.1538% | 160.9% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.00290 | 51.3% | -0.1487% | -155.6% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00178 | 81.6% | -0.1453% | -152.1% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.00292 | 48.9% | -0.1430% | -149.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00137 | 99.8% | 0.1369% | 143.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00184 | -72.0% | 0.1321% | 138.3% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00221 | 55.5% | -0.1226% | -128.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1159% of the gross P&L (11% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.05%).
- Against the market: long side -0.19% a year (Sharpe -0.08), short side 0.15% (Sharpe 0.06; positive = its names lagged the market); long share 430%. Raw: long 7.69%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -415% | 0.20% | 0.80 | 0.03 |
| mid | -652% | 0.31% | 0.32 | 0.34 |
| high | 1166% | -0.56% | -0.43 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.113% | 237.0% | 2478 |
| CDN@2004-01-02 | CDNS | -0.066% | 139.1% | 2517 |
| URI@2004-01-02 | URI | 0.063% | -132.2% | 2491 |
| FTNT@2009-11-18 | FTNT | 0.063% | -131.3% | 2456 |
| UBNT@2011-10-14 | UI | 0.058% | -122.7% | 2015 |
| AMZN@2004-01-02 | AMZN | -0.058% | 121.5% | 2517 |
| RHI@2004-01-02 | RHI | 0.058% | -120.9% | 2517 |
| MXB@2007-11-15 | MSCI | 0.056% | -117.2% | 2410 |
| MU@2004-01-02 | MU | -0.055% | 114.9% | 2517 |
| CPRT@2004-01-02 | CPRT | -0.054% | 113.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00244 | 108.3% | 0.2646% | -55.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00234 | -89.9% | 0.2107% | -44.3% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00251 | 64.9% | 0.1627% | -34.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00193 | 81.6% | -0.1576% | 33.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00296 | -52.5% | -0.1555% | 32.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00155 | 99.8% | 0.1544% | -32.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00136 | 112.2% | -0.1522% | 32.0% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.00366 | 40.2% | 0.1472% | -30.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00258 | 55.4% | -0.1426% | 30.0% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00244 | 55.5% | -0.1355% | 28.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.18 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **89,329**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
