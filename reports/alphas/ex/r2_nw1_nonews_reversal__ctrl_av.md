# r2_nw1_nonews_reversal__ctrl_av

Control for __av: minus z of t-1 where dollar volume of t-1 is at least 1.5x its 63-session mean, news or not.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.44 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.87 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 17% / 4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 12.9% |
| cost-model cost a year | 5.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 1.42% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.58 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.04 | -0.11 |
| residual Sharpe after momentum and reversal | 0.44 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.63 |
| rank IC x 100 | 0.14 | 0.13 |
| IC t-stat | 2.34 | 1.84 |
| P&L t-stat, gross, unsmoothed | 0.12 | -0.33 |
| Sharpe, gross, best-net half-life | 0.81 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.83 | **0.44** | -0.05 | 0.50 | 0.52 |
| unsmoothed (h0) | 0.04 | -0.31 | -0.00 | 0.63 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | -0.00 | -0.05 | 0.03 | 0.23 | -0.19 | -0.59 | 0.02 | -0.22 | 0.11 | 0.23 | 0.15 | 0.17 | 0.03 | 0.48 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.87 | 0.04 | -22.35% | 22.34% | 177.3% |
| 2 | -1.65 | 0.53 | -5.89% | 7.53% | 59.7% |
| 5 | -0.69 | 0.73 | -2.03% | 3.91% | 31.0% |
| 10 | -0.20 | 0.83 | -0.53% | 2.43% | 19.3% |
| 20 | 0.04 | 0.81 | 0.10% | 1.63% | 12.9% |
| 40 | 0.01 | 0.61 | 0.03% | 1.22% | 9.7% |
| 60 | -0.04 | 0.49 | -0.10% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.05 | 0.15 | 0.06 | -0.07 | 0.03 | 0.02 | 0.09 | 0.04 | -0.02 | 0.12 | 0.04 | 0.10 | -0.04 | 0.04 | 0.05 | 0.04 | 0.01 | 0.03 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.63 | 1.16 | 1.82 | -3.92 | 2.33 | 1.39 |
| 2013 | 0.23 | -0.66 | -2.65 | -1.30 | -8.60 | -0.60 | -1.96 |
| 2014 | -0.17 | -1.38 | -2.62 | -2.55 | -7.91 | -1.23 | -2.07 |
| 2015 | 0.40 | 0.30 | -1.11 | 0.53 | -3.35 | 0.26 | -0.76 |
| 2016 | -0.06 | 1.17 | -0.22 | 0.66 | -3.71 | 1.41 | 0.40 |
| 2017 | 0.12 | 1.03 | -0.55 | -1.50 | -6.55 | 1.17 | 0.07 |
| 2018 | 0.23 | 1.59 | 0.16 | 0.83 | -4.17 | 0.99 | -0.04 |
| 2019 | 0.17 | -0.34 | -1.75 | 1.15 | -2.61 | 0.30 | -0.71 |
| 2020 | 0.34 | 1.48 | 0.96 | 1.15 | -1.52 | 1.31 | 0.90 |
| 2021 | -0.10 | 1.76 | 0.92 | -1.14 | -3.65 | 1.74 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.83

- Top 1% of name-days: 54% of the gross P&L (17% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.19% against 2.16%).
- Against the market: long side 0.48% a year (Sharpe 0.33), short side 1.69% (Sharpe 0.96; positive = its names lagged the market); long share 22%. Raw: long 8.33%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.43% | 0.39 | 0.34 |
| mid | 44% | 0.94% | 0.76 | 0.34 |
| high | 37% | 0.79% | 0.63 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.119% | 5.5% | 2327 |
| OSTK@2004-01-02 | OSTK | -0.058% | -2.7% | 2179 |
| TLRY@2018-07-19 | TLRY | 0.052% | 2.4% | 578 |
| CARA@2014-01-31 | CARA | 0.046% | 2.1% | 1345 |
| RETA@2016-05-26 | RETA | -0.045% | -2.1% | 824 |
| FCEL@2004-01-02 | FCEL | 0.041% | 1.9% | 273 |
| IMGN@2004-01-02 | IMGN | -0.041% | -1.9% | 1504 |
| SPWRA@2008-09-30 | SPWR | 0.040% | 1.8% | 2316 |
| TASR@2004-01-02 | AXON | -0.039% | -1.8% | 2266 |
| EROS@2013-11-13 | EROS | -0.039% | -1.8% | 961 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00432 | 199.7% | 0.8638% | 4.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00447 | -87.3% | -0.3900% | -1.8% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00133 | 281.1% | -0.3727% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00346 | 95.2% | -0.3295% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00203 | 140.1% | 0.2843% | 1.3% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00398 | -62.2% | -0.2474% | -1.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00422 | 57.0% | -0.2405% | -1.1% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00786 | -29.0% | 0.2276% | 1.1% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.00531 | -40.1% | -0.2130% | -1.0% |  |
| 2017-08-02 | DVAX@2004-02-19 | DVAX | -0.03696 | 5.6% | -0.2067% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -749% of the gross P&L (18% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.51% against 0.23%).
- Against the market: long side -1.75% a year (Sharpe -0.40), short side 2.05% (Sharpe 0.45; positive = its names lagged the market); long share -597%. Raw: long 5.98%, short -5.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.05% | 0.01 | 0.35 |
| mid | 150% | 0.35% | 0.10 | 0.34 |
| high | -69% | -0.16% | -0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.404% | -172.4% | 47 |
| ZFGN@2014-06-19 | ZFGN | 0.254% | 108.6% | 28 |
| AVII@2004-01-02 | SRPT | 0.230% | 98.1% | 329 |
| LOCK@2012-10-03 |  | 0.224% | 95.9% | 140 |
| URGN@2017-05-04 | URGN | 0.216% | 92.1% | 39 |
| ITCI@2014-01-31 | ITCI | 0.174% | 74.5% | 206 |
| MWK@2019-06-12 | ATER | -0.164% | -70.1% | 28 |
| MSTR@2004-01-02 | MSTR | -0.151% | -64.3% | 368 |
| DNJR@2018-03-20 | BTBT | -0.145% | -61.9% | 19 |
| INSY@2013-05-02 | INSY | -0.142% | -60.7% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.05627 | -72.0% | -4.0504% | -173.2% |  |
| 2015-01-02 | LOCK@2012-10-03 | LOCK | -0.17802 | -14.2% | 2.5198% | 107.7% |  |
| 2020-12-29 | BLNK@2018-02-14 | BLNK | -0.13054 | -13.8% | 1.8077% | 77.3% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.05705 | -29.0% | 1.6529% | 70.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01626 | -87.3% | -1.4204% | -60.7% | yes |
| 2015-10-14 | ZFGN@2014-06-19 | ZFGN | 0.05603 | 23.8% | 1.3340% | 57.0% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.03723 | 35.8% | -1.3339% | -57.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00627 | 193.5% | 1.2141% | 51.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01572 | 73.9% | 1.1608% | 49.6% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.05696 | 18.7% | 1.0624% | 45.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.18 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **16,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
