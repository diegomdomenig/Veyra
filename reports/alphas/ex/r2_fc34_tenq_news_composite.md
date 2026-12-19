# r2_fc34_tenq_news_composite

N = mean of the available 10-Q components (at least 2), each a seasonal surprise SUR clipped +-3 and signed good-positive: +cfo_q / assets[1], -inventory / cogs_ttm, -receivables / revenue_q, +deferred_rev_cur / revenue_ttm (ASC 606 guard), -sbc_q / revenue_q; residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20 from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC34 a).

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 20% / 48% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 4.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.95 | 0.75 |
| residual Sharpe after momentum and reversal | 1.01 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.72 |
| rank IC x 100 | 0.21 | 0.19 |
| IC t-stat | 4.54 | 3.91 |
| P&L t-stat, gross, unsmoothed | 3.37 | 2.66 |
| Sharpe, gross, best-net half-life | 0.59 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.95 | **1.01** | 0.00 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.95 | 1.01 | 0.00 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | -0.05 | -0.01 | -0.01 | -0.03 | 0.03 | 0.08 | -0.22 | 0.05 | 0.03 | 0.01 | 0.06 | 0.06 | 0.06 | 0.09 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.95 | -1.16% | 3.37% | 26.8% |
| 2 | -0.54 | 0.51 | -1.20% | 2.10% | 16.7% |
| 5 | -0.54 | 0.43 | -0.87% | 1.32% | 10.5% |
| 10 | -0.33 | 0.50 | -0.43% | 0.83% | 6.5% |
| 20 | -0.09 | 0.54 | -0.11% | 0.55% | 4.3% |
| 40 | 0.10 | 0.61 | 0.13% | 0.43% | 3.4% |
| 60 | 0.13 | 0.59 | 0.19% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.11 | 0.06 | 0.08 | 0.06 | 0.06 | 0.05 | 0.04 | 0.07 | 0.08 | 0.03 | 0.03 | 0.03 | 0.02 | 0.04 | 0.06 | 0.04 | 0.05 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.70 | -0.58 | 0.70 | -0.58 | 1.60 | 1.25 |
| 2013 | 0.26 | 1.15 | -0.72 | 1.15 | -0.72 | 1.65 | 1.06 |
| 2014 | 0.29 | 0.68 | -0.80 | 0.68 | -0.80 | 2.38 | 1.80 |
| 2015 | 0.28 | 1.34 | -0.29 | 1.34 | -0.29 | 1.64 | 1.09 |
| 2016 | 0.30 | 1.27 | -0.22 | 1.27 | -0.22 | 0.47 | -0.09 |
| 2017 | 0.46 | 2.61 | 1.05 | 2.61 | 1.05 | 0.03 | -0.44 |
| 2018 | 0.23 | 0.09 | -1.55 | 0.09 | -1.55 | 0.61 | 0.14 |
| 2019 | 0.06 | 1.16 | -0.36 | 1.16 | -0.36 | -0.93 | -1.42 |
| 2020 | -0.11 | 0.71 | -0.18 | 0.71 | -0.18 | -2.21 | -2.60 |
| 2021 | 0.15 | 0.29 | -1.23 | 0.29 | -1.23 | 2.00 | 1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.95

- Top 1% of name-days: 34% of the gross P&L (20% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.31% against 2.45%).
- Against the market: long side 0.83% a year (Sharpe 0.33), short side 1.62% (Sharpe 0.65; positive = its names lagged the market); long share 34%. Raw: long 8.27%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.40% | 0.82 | 0.26 |
| mid | -6% | -0.15% | -0.09 | 0.29 |
| high | 49% | 1.20% | 0.77 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.177% | 7.2% | 498 |
| AIR@2004-01-02 | AIR | 0.167% | 6.8% | 654 |
| GBX@2004-01-02 | GBX | 0.160% | 6.5% | 474 |
| RSC@2004-01-02 | REX | -0.151% | -6.2% | 502 |
| GCO@2004-01-02 | GCO | 0.145% | 5.9% | 704 |
| WOR@2004-01-02 | WOR | 0.143% | 5.9% | 587 |
| HIBB@2004-01-02 | HIBB | 0.142% | 5.8% | 704 |
| JBL@2004-01-02 | JBL | 0.133% | 5.4% | 635 |
| BLI@2004-01-02 | BIG | 0.133% | 5.4% | 698 |
| CMN@2004-01-02 |  | 0.128% | 5.2% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00669 | 151.2% | 1.0115% | 4.1% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02312 | 27.8% | -0.6424% | -2.6% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02407 | 24.8% | -0.5973% | -2.4% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.02374 | 24.5% | 0.5812% | 2.4% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.01109 | 43.7% | 0.4846% | 2.0% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01755 | 27.1% | 0.4753% | 1.9% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.05495 | 8.4% | -0.4619% | -1.9% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | 0.03903 | 11.7% | 0.4573% | 1.9% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | 0.02294 | -17.8% | -0.4078% | -1.7% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.02009 | -19.2% | -0.3868% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.10 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **82,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
