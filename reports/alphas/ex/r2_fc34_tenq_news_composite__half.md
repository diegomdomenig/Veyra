# r2_fc34_tenq_news_composite__half

H = half the cash-flow component plus half the mean of the other available components (names where N exists), residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 20% / 20% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.73 |
| IC t-stat (Newey-West, 10 lags) | 4.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 4.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.68 |
| residual Sharpe after momentum and reversal | 1.02 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.66 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 4.96 | 4.53 |
| P&L t-stat, gross, unsmoothed | 3.56 | 2.43 |
| Sharpe, gross, best-net half-life | 0.68 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **1.02** | 0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.99 | 1.02 | 0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.03 | -0.01 | -0.01 | -0.07 | 0.13 | 0.07 | -0.15 | 0.05 | -0.00 | -0.02 | 0.03 | 0.02 | 0.10 | 0.09 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.99 | -0.99% | 3.35% | 26.6% |
| 2 | -0.55 | 0.50 | -1.23% | 2.10% | 16.6% |
| 5 | -0.57 | 0.40 | -0.92% | 1.32% | 10.5% |
| 10 | -0.31 | 0.51 | -0.41% | 0.83% | 6.6% |
| 20 | -0.03 | 0.60 | -0.03% | 0.56% | 4.4% |
| 40 | 0.18 | 0.69 | 0.25% | 0.44% | 3.5% |
| 60 | 0.22 | 0.68 | 0.31% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.15 | 0.10 | 0.12 | 0.11 | 0.08 | 0.06 | 0.07 | 0.07 | 0.08 | 0.05 | 0.06 | 0.07 | 0.02 | 0.04 | 0.05 | 0.06 | 0.08 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.99 | -0.29 | 0.99 | -0.29 | 2.01 | 1.65 |
| 2013 | 0.31 | 0.64 | -1.07 | 0.64 | -1.07 | 2.11 | 1.49 |
| 2014 | 0.29 | 0.73 | -0.72 | 0.73 | -0.72 | 1.93 | 1.39 |
| 2015 | 0.31 | 1.52 | -0.20 | 1.52 | -0.20 | 2.31 | 1.77 |
| 2016 | 0.36 | 1.78 | 0.30 | 1.78 | 0.30 | 0.50 | -0.06 |
| 2017 | 0.52 | 2.62 | 1.08 | 2.62 | 1.08 | -0.12 | -0.59 |
| 2018 | 0.29 | 0.14 | -1.38 | 0.14 | -1.38 | 1.02 | 0.54 |
| 2019 | 0.07 | 0.76 | -0.87 | 0.76 | -0.87 | -1.25 | -1.75 |
| 2020 | -0.08 | 0.65 | -0.20 | 0.65 | -0.20 | -2.55 | -2.94 |
| 2021 | 0.14 | 0.76 | -0.75 | 0.76 | -0.75 | 2.36 | 1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 29% of the gross P&L (20% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.49% against 2.59%).
- Against the market: long side 0.89% a year (Sharpe 0.35), short side 1.68% (Sharpe 0.68; positive = its names lagged the market); long share 35%. Raw: long 8.34%, short -5.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.25% | 0.74 | 0.26 |
| mid | -7% | -0.19% | -0.12 | 0.29 |
| high | 59% | 1.54% | 0.96 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIR@2004-01-02 | AIR | 0.154% | 5.9% | 654 |
| RSC@2004-01-02 | REX | -0.147% | -5.7% | 502 |
| BLI@2004-01-02 | BIG | 0.133% | 5.1% | 698 |
| JBL@2004-01-02 | JBL | 0.132% | 5.1% | 635 |
| CMN@2004-01-02 |  | 0.130% | 5.0% | 506 |
| GBX@2004-01-02 | GBX | 0.127% | 4.9% | 474 |
| CIEN@2004-01-02 | CIEN | -0.126% | -4.9% | 505 |
| SLP@2004-03-17 | SLP | -0.122% | -4.7% | 134 |
| WOR@2004-01-02 | WOR | 0.122% | 4.7% | 587 |
| SAFM@2004-01-02 | SAFM | 0.122% | 4.7% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00600 | 151.2% | 0.9070% | 3.5% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.02647 | 24.5% | 0.6478% | 2.5% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02322 | 27.8% | -0.6452% | -2.5% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02048 | 27.1% | 0.5547% | 2.1% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.01950 | 24.8% | -0.4839% | -1.9% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.05508 | 8.4% | -0.4630% | -1.8% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.01031 | 43.7% | 0.4504% | 1.7% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | 0.03819 | 11.7% | 0.4475% | 1.7% |  |
| 2017-04-26 | CONN@2004-01-02 | CONN | 0.02296 | 18.2% | 0.4190% | 1.6% |  |
| 2021-07-20 | GBX@2004-01-02 | GBX | -0.07642 | 4.8% | -0.3683% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.11 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **83,575**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
