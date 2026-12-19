# r2_fc34_tenq_news_composite__cfo

Component alone: +SUR(cfo_q / assets[1]) clipped +-3, residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 21% / 3% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 2.12 |
| IC t-stat (Newey-West, 10 lags) | 5.72 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 5.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.78 |
| residual Sharpe after momentum and reversal | 1.08 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.78 |
| rank IC x 100 | 0.29 | 0.30 |
| IC t-stat | 5.72 | 5.77 |
| P&L t-stat, gross, unsmoothed | 3.41 | 2.38 |
| Sharpe, gross, best-net half-life | 0.55 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.08** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.10 | 1.08 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.02 | -0.02 | 0.01 | -0.13 | 0.30 | -0.01 | 0.03 | 0.07 | -0.07 | -0.10 | -0.01 | -0.05 | 0.15 | 0.14 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 1.10 | -0.86% | 3.38% | 26.8% |
| 2 | -0.64 | 0.45 | -1.39% | 2.12% | 16.8% |
| 5 | -0.67 | 0.30 | -1.09% | 1.33% | 10.6% |
| 10 | -0.33 | 0.50 | -0.43% | 0.84% | 6.7% |
| 20 | -0.16 | 0.49 | -0.20% | 0.58% | 4.6% |
| 40 | 0.03 | 0.56 | 0.05% | 0.46% | 3.7% |
| 60 | 0.07 | 0.55 | 0.10% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.21 | 0.18 | 0.18 | 0.18 | 0.15 | 0.13 | 0.12 | 0.11 | 0.13 | 0.11 | 0.13 | 0.16 | 0.13 | 0.14 | 0.14 | 0.16 | 0.15 | 0.16 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.53 | 0.14 | 1.53 | 0.14 | 1.95 | 1.52 |
| 2013 | 0.33 | 0.66 | -1.28 | 0.66 | -1.28 | 0.95 | 0.31 |
| 2014 | 0.39 | 1.18 | -0.45 | 1.18 | -0.45 | 1.18 | 0.64 |
| 2015 | 0.36 | 1.63 | -0.12 | 1.63 | -0.12 | 1.91 | 1.34 |
| 2016 | 0.30 | 2.08 | 0.56 | 2.08 | 0.56 | 0.11 | -0.47 |
| 2017 | 0.36 | 3.01 | 1.51 | 3.01 | 1.51 | 0.00 | -0.47 |
| 2018 | 0.31 | 0.57 | -0.87 | 0.57 | -0.87 | 2.59 | 2.08 |
| 2019 | 0.04 | -0.10 | -1.69 | -0.10 | -1.69 | -1.40 | -1.93 |
| 2020 | 0.05 | 0.43 | -0.53 | 0.43 | -0.53 | -2.23 | -2.60 |
| 2021 | 0.44 | 0.67 | -0.79 | 0.67 | -0.79 | 2.19 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 5% of the gross P&L (21% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.70% against 2.75%).
- Against the market: long side 0.84% a year (Sharpe 0.33), short side 1.88% (Sharpe 0.76; positive = its names lagged the market); long share 31%. Raw: long 8.47%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.31% | 0.79 | 0.26 |
| mid | -3% | -0.09% | -0.06 | 0.29 |
| high | 56% | 1.53% | 0.95 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | 0.185% | 6.7% | 324 |
| AIR@2004-01-02 | AIR | 0.158% | 5.7% | 687 |
| EXPR@2010-05-13 | EXPR | -0.137% | -5.0% | 462 |
| RSC@2004-01-02 | REX | -0.133% | -4.8% | 502 |
| CPAA@2016-09-15 | SMPL | -0.127% | -4.6% | 148 |
| ADBE@2004-01-02 | ADBE | 0.127% | 4.6% | 686 |
| RH@2012-11-02 | RH | 0.122% | 4.5% | 551 |
| SLP@2004-03-17 | SLP | -0.119% | -4.3% | 134 |
| JCP@2004-01-02 | JCP | 0.111% | 4.0% | 401 |
| FRAN@2011-07-22 | FRAN | -0.108% | -3.9% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00522 | 151.2% | 0.7895% | 2.9% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01882 | 38.4% | 0.7223% | 2.6% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02776 | 24.8% | 0.6889% | 2.5% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.05025 | 12.2% | 0.6151% | 2.2% |  |
| 2018-10-22 | UNFI@2004-01-02 | UNFI | 0.06889 | -8.4% | -0.5818% | -2.1% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01970 | 27.1% | 0.5336% | 1.9% |  |
| 2020-10-20 | SFIX@2017-11-17 | SFIX | 0.09318 | 4.8% | 0.4428% | 1.6% |  |
| 2016-01-29 | MU@2004-01-02 | MU | -0.03723 | 11.6% | -0.4313% | -1.6% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02085 | -20.7% | 0.4310% | 1.6% |  |
| 2021-01-29 | AGYS@2004-01-02 | AGYS | 0.05586 | -7.4% | -0.4133% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.18 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **82,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
