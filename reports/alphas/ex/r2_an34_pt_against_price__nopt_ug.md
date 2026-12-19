# r2_an34_pt_against_price__nopt_ug

As nopt (no old target), ungated: both legs against every other universe name at 0.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 235% / 38% / -196% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0056 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / 0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | 0.03 |
| residual Sharpe after momentum and reversal | 0.08 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.03 |
| rank IC x 100 | 0.09 | -0.07 |
| IC t-stat | 0.48 | -0.50 |
| P&L t-stat, gross, unsmoothed | 0.22 | 0.11 |
| Sharpe, gross, best-net half-life | -0.06 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **0.08** | -0.08 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.07 | 0.08 | -0.08 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.06 | 0.01 | 0.02 | -0.01 | -0.02 | -0.16 | -0.04 | -0.06 | -0.09 | 0.05 | 0.08 | 0.09 | 0.07 | 0.01 | 0.06 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.07 | -1.18% | 1.14% | 9.0% |
| 2 | -0.46 | -0.07 | -1.29% | 0.87% | 6.9% |
| 5 | -0.47 | -0.11 | -1.28% | 0.76% | 6.0% |
| 10 | -0.44 | -0.10 | -1.14% | 0.66% | 5.2% |
| 20 | -0.44 | -0.12 | -1.07% | 0.55% | 4.3% |
| 40 | -0.39 | -0.09 | -0.88% | 0.45% | 3.6% |
| 60 | -0.37 | -0.06 | -0.79% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.10 | 0.09 | 0.06 | 0.04 | 0.09 | 0.05 | 0.07 | 0.04 | -0.00 | -0.10 | -0.09 | -0.09 | -0.08 | -0.08 | -0.04 | -0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.47 | -0.23 | 0.47 | -0.23 | 1.32 | 0.96 |
| 2013 | -0.40 | -0.11 | -0.66 | -0.11 | -0.66 | -1.33 | -1.68 |
| 2014 | 0.07 | 0.37 | -0.13 | 0.37 | -0.13 | -0.76 | -1.05 |
| 2015 | 0.37 | 0.58 | 0.19 | 0.58 | 0.19 | -0.83 | -1.11 |
| 2016 | -0.05 | -1.25 | -1.62 | -1.25 | -1.62 | -0.20 | -0.52 |
| 2017 | 0.97 | 0.44 | -0.07 | 0.44 | -0.07 | 0.20 | -0.13 |
| 2018 | 0.91 | 0.05 | -0.41 | 0.05 | -0.41 | -0.24 | -0.50 |
| 2019 | 0.52 | -0.10 | -0.68 | -0.10 | -0.68 | 0.16 | -0.18 |
| 2020 | -0.15 | -0.08 | -0.60 | -0.08 | -0.60 | -0.14 | -0.45 |
| 2021 | -0.70 | 0.36 | -0.09 | 0.36 | -0.09 | 1.30 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: 235% of the gross P&L (38% of the absolute contributions); top 10 names: -196%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.19% against 0.19%).
- Against the market: long side -0.98% a year (Sharpe -0.35), short side 1.15% (Sharpe 0.47; positive = its names lagged the market); long share -564%. Raw: long 6.12%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -88% | -0.16% | -0.11 | 0.19 |
| mid | 155% | 0.29% | 0.16 | 0.28 |
| high | 33% | 0.06% | 0.03 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | -0.178% | -96.2% | 1460 |
| BBG@2004-12-10 | HPR | -0.167% | -90.0% | 1264 |
| ZONA@2004-01-02 | RPRX | 0.154% | 82.9% | 674 |
| BCRX@2004-01-02 | BCRX | -0.145% | -78.2% | 859 |
| AVXS@2016-02-11 |  | -0.131% | -70.6% | 141 |
| FANG@2012-10-12 | FANG | 0.111% | 59.8% | 1815 |
| OAS@2010-06-17 | OAS | -0.104% | -56.1% | 1644 |
| TTPH@2013-03-20 | TTPH | -0.103% | -55.5% | 332 |
| TWTR@2013-11-07 | TWTR | 0.101% | 54.7% | 1540 |
| TSLA@2010-06-29 | TSLA | 0.099% | 53.4% | 2254 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.01731 | -68.8% | 1.1907% | 64.3% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01434 | 81.6% | -1.1694% | -63.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02005 | 50.0% | -1.0035% | -54.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01357 | -71.0% | -0.9635% | -52.0% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.02402 | 39.7% | -0.9531% | -51.5% |  |
| 2015-06-23 | GDOT@2010-07-22 | GDOT | -0.01819 | 40.6% | -0.7378% | -39.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00782 | -89.9% | -0.7030% | -38.0% | yes |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00794 | -81.2% | 0.6446% | 34.8% | yes |
| 2016-11-30 | OAS@2010-06-17 | OAS | -0.02183 | 27.7% | -0.6053% | -32.7% |  |
| 2018-04-16 | ACIA@2016-05-13 | ACIA | -0.01529 | -36.0% | 0.5500% | 29.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.03 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **92,353**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
