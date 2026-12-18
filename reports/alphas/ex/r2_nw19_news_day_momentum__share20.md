# r2_nw19_news_day_momentum__share20

Main among names with 20% or more news days (the most covered), gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 16% / 217% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.08 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.12 | 0.08 |
| residual Sharpe after momentum and reversal | 0.02 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.02 |
| rank IC x 100 | 0.03 | -0.04 |
| IC t-stat | 0.64 | -0.81 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.22 |
| Sharpe, gross, best-net half-life | 0.11 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.02** | 0.27 | 0.03 | 0.05 |
| unsmoothed (h0) | 0.12 | 0.02 | 0.27 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.13 | 0.05 | -0.03 | 0.09 | 0.21 | -0.08 | 0.15 | 0.00 | -0.13 | -0.09 | -0.14 | -0.09 | 0.16 | 0.08 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.12 | -1.04% | 1.44% | 11.5% |
| 2 | -0.10 | 0.08 | -0.54% | 0.75% | 6.0% |
| 5 | -0.08 | 0.08 | -0.42% | 0.58% | 4.6% |
| 10 | -0.05 | 0.09 | -0.25% | 0.50% | 4.0% |
| 20 | -0.05 | 0.09 | -0.23% | 0.44% | 3.5% |
| 40 | -0.04 | 0.10 | -0.18% | 0.40% | 3.2% |
| 60 | -0.02 | 0.11 | -0.10% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.03 | 0.01 | 0.02 | 0.00 | 0.01 | 0.01 | 0.01 | 0.00 | 0.01 | -0.00 | -0.01 | 0.00 | -0.01 | -0.02 | -0.00 | 0.01 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -1.02 | -1.35 | -1.02 | -1.35 | -1.50 | -1.66 |
| 2013 | -0.07 | -0.82 | -1.14 | -0.82 | -1.14 | -0.65 | -0.79 |
| 2014 | -0.03 | 0.05 | -0.37 | 0.05 | -0.37 | -0.09 | -0.23 |
| 2015 | -0.13 | -2.39 | -2.82 | -2.39 | -2.82 | -2.15 | -2.28 |
| 2016 | -0.16 | -0.45 | -0.71 | -0.45 | -0.71 | 0.03 | -0.09 |
| 2017 | 0.18 | 0.69 | 0.32 | 0.69 | 0.32 | 0.66 | 0.51 |
| 2018 | 0.04 | 1.17 | 0.83 | 1.17 | 0.83 | 1.26 | 1.11 |
| 2019 | 0.04 | -0.60 | -0.93 | -0.60 | -0.93 | -0.25 | -0.41 |
| 2020 | 0.28 | 1.93 | 1.71 | 1.93 | 1.71 | 1.68 | 1.56 |
| 2021 | 0.05 | 1.12 | 0.86 | 1.12 | 0.86 | 1.11 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 101% of the gross P&L (16% of the absolute contributions); top 10 names: 217%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.50% against 0.65%).
- Against the market: long side 1.12% a year (Sharpe 0.20), short side -0.40% (Sharpe -0.08; positive = its names lagged the market); long share 156%. Raw: long 8.89%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | -0.44% | -0.57 | 0.01 |
| mid | 99% | 0.65% | 0.39 | 0.04 |
| high | 68% | 0.44% | 0.08 | 0.94 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.682% | 104.8% | 2324 |
| AMD@2004-01-02 | AMD | 0.632% | 97.0% | 1297 |
| P@2011-06-15 | P | -0.502% | -77.2% | 1455 |
| FSLR@2006-11-17 | FSLR | 0.494% | 75.8% | 1273 |
| MU@2004-01-02 | MU | 0.398% | 61.2% | 2119 |
| VRX@2004-01-02 | BHC | 0.383% | 58.9% | 1611 |
| MRNA@2018-12-07 | MRNA | 0.377% | 57.9% | 383 |
| VIA.B@2004-01-02 | VIAC | -0.363% | -55.7% | 2316 |
| RIMM@2004-01-02 | BB | -0.352% | -54.0% | 1313 |
| TKMR@2010-11-15 | ABUS | -0.339% | -52.1% | 301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03480 | 73.9% | -2.5700% | -39.5% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.04296 | 45.5% | 1.9558% | 30.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03568 | -51.5% | 1.8360% | 28.2% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.04272 | 40.8% | -1.7422% | -26.8% |  |
| 2019-10-22 | BIIB@2004-01-02 | BIIB | -0.05854 | 26.1% | -1.5285% | -23.5% |  |
| 2017-03-13 | MBLY@2014-08-01 | MBLY | 0.05380 | 28.2% | 1.5195% | 23.4% |  |
| 2016-04-12 | HZNP@2011-07-28 | HZNP | -0.05266 | -26.3% | 1.3873% | 21.3% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.02142 | 57.2% | 1.2254% | 18.8% |  |
| 2020-02-05 | BIIB@2004-01-02 | BIIB | -0.06722 | 17.5% | -1.1764% | -18.1% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.02413 | 46.6% | -1.1254% | -17.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.05 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **71,059**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
