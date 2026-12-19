# r2_fc34_tenq_news_composite__inv

Component alone: -SUR(inventory / cogs_ttm) clipped +-3, residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 17% / 88% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.32 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 0.31 |
| residual Sharpe after momentum and reversal | 0.40 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.29 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.42 | 1.23 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.05 |
| Sharpe, gross, best-net half-life | -0.13 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.30 |
| best-net half-life | 60 | 40 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.40** | 0.06 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.40 | 0.06 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.03 | -0.02 | 0.02 | 0.02 | 0.10 | 0.04 | -0.07 | 0.06 | -0.09 | -0.10 | -0.04 | -0.02 | 0.10 | 0.05 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.40 | -2.09% | 2.88% | 22.9% |
| 2 | -0.66 | 0.26 | -1.52% | 1.91% | 15.2% |
| 5 | -0.75 | 0.08 | -1.45% | 1.37% | 10.9% |
| 10 | -0.59 | 0.03 | -0.94% | 0.75% | 6.0% |
| 20 | -0.56 | -0.09 | -0.90% | 0.50% | 4.0% |
| 40 | -0.51 | -0.13 | -0.83% | 0.38% | 3.0% |
| 60 | -0.50 | -0.13 | -0.81% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.02 | 0.01 | 0.01 | -0.00 | 0.03 | 0.03 | -0.00 | 0.03 | 0.02 | 0.03 | 0.02 | 0.03 | 0.02 | 0.01 | 0.01 | -0.00 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.73 | 0.71 | 1.73 | 0.71 | -0.43 | -0.70 |
| 2013 | -0.09 | 0.40 | -1.17 | 0.40 | -1.17 | -0.05 | -0.46 |
| 2014 | 0.20 | 0.33 | -1.22 | 0.33 | -1.22 | 0.14 | -0.31 |
| 2015 | 0.02 | 1.22 | -0.08 | 1.22 | -0.08 | 0.68 | 0.27 |
| 2016 | 0.02 | -0.61 | -1.83 | -0.61 | -1.83 | 0.02 | -0.40 |
| 2017 | 0.17 | 0.47 | -1.34 | 0.47 | -1.34 | -0.59 | -1.06 |
| 2018 | 0.23 | 0.29 | -1.05 | 0.29 | -1.05 | 1.58 | 1.23 |
| 2019 | 0.04 | 0.01 | -1.27 | 0.01 | -1.27 | -0.20 | -0.53 |
| 2020 | -0.08 | 1.19 | 0.34 | 1.19 | 0.34 | -1.35 | -1.71 |
| 2021 | -0.06 | -0.65 | -1.85 | -0.65 | -1.85 | -0.69 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 72% of the gross P&L (17% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.02% against 0.99%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side 0.95% (Sharpe 0.36; positive = its names lagged the market); long share 4%. Raw: long 5.10%, short -4.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.35% | 0.19 | 0.24 |
| mid | 26% | 0.26% | 0.16 | 0.23 |
| high | 39% | 0.39% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.271% | 27.3% | 438 |
| HIBB@2004-01-02 | HIBB | 0.240% | 24.2% | 636 |
| JCP@2004-01-02 | JCP | 0.213% | 21.5% | 315 |
| MU@2004-01-02 | MU | -0.199% | -20.1% | 478 |
| AMBA@2012-10-10 | AMBA | 0.186% | 18.8% | 521 |
| SCHN@2004-01-02 | SCHN | -0.172% | -17.4% | 478 |
| CMN@2004-01-02 |  | 0.170% | 17.1% | 398 |
| JBL@2004-01-02 | JBL | 0.169% | 17.0% | 472 |
| FIVE@2012-07-19 | FIVE | -0.162% | -16.3% | 576 |
| LAKE@2004-01-02 | LAKE | 0.154% | 15.5% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-21 | RAVN@2004-01-02 | RAVN | -0.01799 | 49.3% | -0.8863% | -8.9% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.03599 | 24.5% | 0.8810% | 8.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01989 | 42.6% | 0.8472% | 8.6% |  |
| 2019-04-05 | CYBX@2004-01-02 | LIVN | -0.02696 | -27.9% | 0.7516% | 7.6% |  |
| 2016-10-06 | ZUMZ@2005-05-06 | ZUMZ | -0.04246 | 15.8% | -0.6693% | -6.8% |  |
| 2020-06-24 | LAKE@2004-01-02 | LAKE | 0.03662 | 16.3% | 0.5957% | 6.0% |  |
| 2020-04-29 | BOOM@2004-01-02 | BOOM | -0.04217 | 13.8% | -0.5803% | -5.9% |  |
| 2020-04-06 | FL@2004-01-02 | FL | 0.02732 | 20.6% | 0.5637% | 5.7% |  |
| 2015-06-22 | AMBA@2012-10-10 | AMBA | -0.02599 | -20.9% | 0.5442% | 5.5% |  |
| 2020-04-06 | URBN@2004-01-02 | URBN | -0.02481 | 20.0% | -0.4973% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **82,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
