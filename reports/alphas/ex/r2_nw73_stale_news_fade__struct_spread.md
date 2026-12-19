# r2_nw73_stale_news_fade__struct_spread

Post-hoc: structural contrast: -z[k] where at least half the day's articles are structurally stale, +z[k] where none is.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.11 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.72 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 33% / 15% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.03 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.67 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.67 |
| residual Sharpe after momentum and reversal | 1.11 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.63 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.57 | 0.42 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.24 |
| Sharpe, gross, best-net half-life | 0.45 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **1.11** | 0.00 | -0.26 | 0.13 |
| unsmoothed (h0) | 0.68 | 0.98 | -0.01 | -0.31 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.04 | 0.03 | 0.01 | -0.14 | 0.29 | 0.11 | 0.12 | 0.13 | -0.10 | -0.12 | -0.08 | -0.10 | 0.05 | 0.13 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.68 | -7.19% | 9.50% | 75.4% |
| 2 | -1.03 | 0.76 | -2.80% | 4.61% | 36.6% |
| 5 | -0.81 | 0.60 | -1.73% | 2.76% | 21.9% |
| 10 | -0.66 | 0.45 | -1.20% | 1.78% | 14.1% |
| 20 | -0.45 | 0.41 | -0.73% | 1.15% | 9.2% |
| 40 | -0.25 | 0.43 | -0.39% | 0.82% | 6.5% |
| 60 | -0.14 | 0.45 | -0.23% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | 0.07 | 0.05 | 0.04 | 0.01 | 0.01 | 0.01 | -0.04 | -0.08 | -0.05 | 0.02 | 0.04 | 0.04 | 0.03 | 0.05 | 0.00 | 0.09 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.52 | -1.59 | 0.28 | -2.67 | -1.28 | -1.97 |
| 2013 | -0.07 | 0.98 | -1.62 | 0.61 | -3.15 | 1.78 | 1.01 |
| 2014 | -0.19 | 1.01 | -1.47 | 1.70 | -1.89 | 0.72 | 0.03 |
| 2015 | 0.31 | 0.89 | -1.09 | 0.38 | -2.33 | 1.79 | 1.18 |
| 2016 | -0.08 | 0.54 | -1.43 | -0.33 | -3.04 | -0.70 | -1.39 |
| 2017 | -0.03 | 1.29 | -0.71 | 1.35 | -1.62 | 1.92 | 1.30 |
| 2018 | 0.06 | 0.72 | -1.02 | 0.16 | -2.57 | 0.74 | 0.20 |
| 2019 | 0.10 | 0.81 | -0.87 | 0.61 | -1.78 | -0.13 | -0.75 |
| 2020 | 0.13 | 0.45 | -0.84 | 0.87 | -1.01 | -1.79 | -2.28 |
| 2021 | 0.06 | 0.82 | -0.56 | 1.33 | -0.70 | 2.05 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: 75% of the gross P&L (33% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.81% against 2.06%).
- Against the market: long side 1.15% a year (Sharpe 0.51), short side 0.91% (Sharpe 0.39; positive = its names lagged the market); long share 56%. Raw: long 9.01%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.40% | 0.29 | 0.20 |
| mid | 77% | 1.60% | 0.88 | 0.30 |
| high | 3% | 0.06% | 0.04 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | -0.173% | -8.4% | 409 |
| AMC@2013-12-18 | AMC | 0.117% | 5.7% | 1485 |
| AVII@2004-01-02 | SRPT | 0.105% | 5.1% | 2325 |
| DVAX@2004-02-19 | DVAX | -0.105% | -5.1% | 970 |
| RETA@2016-05-26 | RETA | 0.098% | 4.7% | 753 |
| HTI@2004-11-01 | HALO | 0.091% | 4.4% | 2495 |
| NLNK@2011-11-11 | NLNK | 0.090% | 4.4% | 1048 |
| MMR@2004-01-02 |  | 0.086% | 4.2% | 375 |
| TSLA@2010-06-29 | TSLA | -0.079% | -3.8% | 2517 |
| WFR@2004-01-02 | SUNE | 0.076% | 3.7% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01405 | -61.9% | -0.8703% | -4.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00901 | 95.2% | 0.8576% | 4.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00739 | 87.0% | 0.6433% | 3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00477 | 121.7% | 0.5805% | 2.8% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.01081 | 51.7% | 0.5584% | 2.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00577 | 96.0% | -0.5536% | -2.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00846 | 57.0% | 0.4821% | 2.3% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | 0.01272 | 37.5% | 0.4774% | 2.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00611 | 71.9% | -0.4397% | -2.1% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.01382 | 30.5% | 0.4219% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 57% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.27% against 2.57%).
- Against the market: long side 1.73% a year (Sharpe 0.57), short side 0.85% (Sharpe 0.28; positive = its names lagged the market); long share 67%. Raw: long 9.58%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.14% | 0.07 | 0.19 |
| mid | 53% | 1.35% | 0.55 | 0.29 |
| high | 42% | 1.08% | 0.46 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.224% | 8.7% | 600 |
| CCXI@2012-02-08 | CCXI | -0.191% | -7.5% | 76 |
| AMC@2013-12-18 | AMC | 0.181% | 7.1% | 347 |
| TLRY@2018-07-19 | TLRY | -0.169% | -6.6% | 112 |
| VVUS@2004-01-02 | VVUS | 0.140% | 5.5% | 198 |
| DVAX@2004-02-19 | DVAX | -0.135% | -5.3% | 145 |
| ESPR@2013-06-26 | ESPR | 0.125% | 4.9% | 279 |
| RETA@2016-05-26 | RETA | 0.121% | 4.7% | 76 |
| INSY@2013-05-02 | INSY | -0.121% | -4.7% | 268 |
| RJET@2004-05-27 | RJET | -0.115% | -4.5% | 151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.02267 | -61.9% | -1.4043% | -5.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01324 | 95.2% | 1.2605% | 4.9% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.02211 | 52.9% | -1.1698% | -4.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00623 | 171.6% | 1.0687% | 4.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01218 | 77.5% | 0.9441% | 3.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00845 | 92.7% | -0.7829% | -3.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01301 | 57.0% | 0.7414% | 2.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01025 | 68.1% | 0.6975% | 2.7% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | -0.01582 | -43.6% | 0.6901% | 2.7% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.03683 | 18.7% | 0.6870% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.11 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **84,359**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
