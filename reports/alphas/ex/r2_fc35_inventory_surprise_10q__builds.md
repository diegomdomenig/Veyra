# r2_fc35_inventory_surprise_10q__builds

Builds only: -max(SUR(d), 0), 0 for the other eligible names; SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 40; other names neutral; no position on sessions with fewer than 30 live names (FC35 e).

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 45% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.51 |
| residual Sharpe after momentum and reversal | 0.44 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.48 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.94 | 1.77 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.72 |
| Sharpe, gross, best-net half-life | 0.15 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.02 |
| best-net half-life | 40 | 20 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.44** | 0.08 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.48 | 0.44 | 0.08 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.00 | -0.02 | 0.01 | -0.02 | 0.18 | -0.01 | -0.05 | 0.14 | -0.06 | -0.07 | -0.01 | 0.02 | 0.13 | 0.09 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.48 | -1.07% | 1.79% | 14.2% |
| 2 | -0.47 | 0.29 | -0.89% | 1.18% | 9.4% |
| 5 | -0.35 | 0.28 | -0.62% | 0.86% | 6.8% |
| 10 | -0.25 | 0.25 | -0.41% | 0.58% | 4.6% |
| 20 | -0.21 | 0.19 | -0.35% | 0.42% | 3.4% |
| 40 | -0.20 | 0.15 | -0.34% | 0.35% | 2.7% |
| 60 | -0.20 | 0.12 | -0.35% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.06 | 0.06 | 0.05 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.02 | 0.04 | 0.03 | 0.02 | 0.04 | 0.02 | 0.04 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.31 | 0.42 | 1.31 | 0.42 | 0.10 | -0.18 |
| 2013 | -0.02 | 0.22 | -0.98 | 0.22 | -0.98 | 0.57 | 0.13 |
| 2014 | 0.38 | 2.06 | 0.95 | 2.06 | 0.95 | 0.25 | -0.16 |
| 2015 | 0.11 | 0.23 | -0.89 | 0.23 | -0.89 | 0.04 | -0.37 |
| 2016 | 0.24 | 1.08 | -0.08 | 1.08 | -0.08 | 1.36 | 0.94 |
| 2017 | -0.02 | -0.80 | -2.00 | -0.80 | -2.00 | -1.10 | -1.55 |
| 2018 | 0.14 | 1.16 | 0.05 | 1.16 | 0.05 | 0.84 | 0.49 |
| 2019 | -0.33 | -1.55 | -2.54 | -1.55 | -2.54 | -0.16 | -0.49 |
| 2020 | -0.06 | -0.23 | -0.98 | -0.23 | -0.98 | -0.81 | -1.07 |
| 2021 | 0.32 | 1.52 | 0.57 | 1.52 | 0.57 | 0.89 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -14% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.93% against 0.96%).
- Against the market: long side 0.35% a year (Sharpe 0.15), short side 0.60% (Sharpe 0.25; positive = its names lagged the market); long share 37%. Raw: long 7.88%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.96% | 0.75 | 0.29 |
| mid | -8% | -0.08% | -0.06 | 0.29 |
| high | 8% | 0.08% | 0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KSS@2004-01-02 | KSS | -0.206% | -21.4% | 1174 |
| FSLR@2006-11-17 | FSLR | 0.151% | 15.7% | 1277 |
| HPQ@2004-01-02 | HPQ | 0.148% | 15.3% | 1548 |
| CONN@2004-01-02 | CONN | 0.123% | 12.8% | 960 |
| JOYG@2004-01-02 |  | 0.117% | 12.2% | 813 |
| LTD@2004-01-02 | LB | -0.112% | -11.6% | 1488 |
| MDT@2004-01-02 | MDT | -0.110% | -11.4% | 214 |
| BBBY@2004-01-02 | BBBY | -0.098% | -10.2% | 1333 |
| AVAV@2007-01-23 | AVAV | 0.091% | 9.5% | 1215 |
| ANF@2004-01-02 | ANF | -0.088% | -9.2% | 1417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01147 | 52.1% | 0.5980% | 6.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00487 | -92.8% | 0.4517% | 4.7% | yes |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.06993 | 6.3% | -0.4377% | -4.6% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01414 | 30.3% | 0.4281% | 4.5% |  |
| 2012-07-27 | MDT@2004-01-02 | MDT | -0.10382 | 3.9% | -0.4063% | -4.2% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00986 | 40.2% | 0.3965% | 4.1% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00921 | 42.6% | 0.3924% | 4.1% |  |
| 2021-01-19 | COHR@2004-01-02 | COHR | -0.01298 | 29.7% | -0.3849% | -4.0% |  |
| 2019-01-17 | SIG@2004-11-16 | SIG | -0.01492 | -24.7% | 0.3680% | 3.8% |  |
| 2012-07-27 | DOV@2004-01-02 | DOV | 0.09060 | 4.0% | 0.3636% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.00 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **85,164**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
