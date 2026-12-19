# r2_fc34_tenq_news_composite__wc

W = the mean of the cash-flow, inventory and receivables components (at least 2), residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 19% / 40% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.77 |
| IC t-stat (Newey-West, 10 lags) | 5.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 5.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.83 |
| residual Sharpe after momentum and reversal | 1.08 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.81 |
| rank IC x 100 | 0.24 | 0.22 |
| IC t-stat | 5.13 | 4.43 |
| P&L t-stat, gross, unsmoothed | 3.70 | 2.81 |
| Sharpe, gross, best-net half-life | 0.28 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **1.08** | 0.05 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.07 | 1.08 | 0.05 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.02 | -0.02 | 0.01 | -0.11 | 0.21 | 0.01 | -0.06 | 0.06 | -0.05 | -0.08 | -0.01 | -0.02 | 0.11 | 0.10 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 1.07 | -0.71% | 3.26% | 25.9% |
| 2 | -0.53 | 0.48 | -1.21% | 2.06% | 16.4% |
| 5 | -0.61 | 0.29 | -1.04% | 1.28% | 10.2% |
| 10 | -0.42 | 0.33 | -0.60% | 0.82% | 6.5% |
| 20 | -0.25 | 0.31 | -0.36% | 0.56% | 4.4% |
| 40 | -0.16 | 0.30 | -0.23% | 0.42% | 3.4% |
| 60 | -0.15 | 0.28 | -0.22% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.14 | 0.13 | 0.11 | 0.07 | 0.07 | 0.10 | 0.10 | 0.12 | 0.13 | 0.10 | 0.08 | 0.09 | 0.09 | 0.06 | 0.06 | 0.06 | 0.04 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.84 | -0.39 | 0.84 | -0.39 | 1.72 | 1.39 |
| 2013 | 0.19 | 0.94 | -0.85 | 0.94 | -0.85 | 1.49 | 0.95 |
| 2014 | 0.32 | 2.44 | 0.97 | 2.44 | 0.97 | 1.12 | 0.62 |
| 2015 | 0.33 | 1.88 | 0.21 | 1.88 | 0.21 | 1.45 | 0.97 |
| 2016 | 0.40 | 1.68 | 0.30 | 1.68 | 0.30 | -0.20 | -0.69 |
| 2017 | 0.39 | 2.50 | 1.09 | 2.50 | 1.09 | -0.67 | -1.13 |
| 2018 | 0.36 | 0.32 | -1.28 | 0.32 | -1.28 | 1.55 | 1.12 |
| 2019 | 0.11 | 0.45 | -1.02 | 0.45 | -1.02 | -0.74 | -1.19 |
| 2020 | -0.07 | 0.00 | -0.85 | 0.00 | -0.85 | -2.97 | -3.32 |
| 2021 | 0.14 | 0.81 | -0.75 | 0.81 | -0.75 | 1.20 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 37% of the gross P&L (19% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.68% against 2.78%).
- Against the market: long side 1.36% a year (Sharpe 0.54), short side 1.39% (Sharpe 0.58; positive = its names lagged the market); long share 49%. Raw: long 8.51%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.67% | 0.94 | 0.26 |
| mid | -1% | -0.03% | -0.02 | 0.27 |
| high | 41% | 1.14% | 0.73 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.213% | 7.7% | 444 |
| JBL@2004-01-02 | JBL | 0.204% | 7.3% | 598 |
| GCO@2004-01-02 | GCO | 0.190% | 6.8% | 698 |
| HIBB@2004-01-02 | HIBB | 0.181% | 6.5% | 681 |
| CMN@2004-01-02 |  | 0.167% | 6.0% | 491 |
| JCP@2004-01-02 | JCP | 0.164% | 5.9% | 372 |
| SAFM@2004-01-02 | SAFM | 0.158% | 5.7% | 699 |
| RSC@2004-01-02 | REX | -0.155% | -5.6% | 502 |
| AIR@2004-01-02 | AIR | 0.126% | 4.5% | 581 |
| CPAA@2016-09-15 | SMPL | -0.122% | -4.4% | 132 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00806 | 151.2% | 1.2182% | 4.4% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.03097 | 24.5% | 0.7580% | 2.7% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | -0.01233 | 49.3% | -0.6076% | -2.2% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.07214 | 8.4% | -0.6064% | -2.2% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02440 | 24.8% | 0.6054% | 2.2% |  |
| 2021-02-01 | MTSI@2012-03-15 | MTSI | 0.04535 | 9.9% | 0.4490% | 1.6% |  |
| 2016-01-15 | MU@2004-01-02 | MU | -0.05548 | -7.8% | 0.4339% | 1.6% |  |
| 2020-06-29 | VVI@2004-01-02 | VVI | 0.02339 | 18.2% | 0.4248% | 1.5% |  |
| 2016-01-21 | MU@2004-01-02 | MU | -0.04961 | 8.0% | -0.3949% | -1.4% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.01744 | 22.2% | -0.3877% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.15 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **83,673**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
