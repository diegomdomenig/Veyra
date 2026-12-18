# r2_fs29_cover_vs_bs_gap__tails

The main score only where |X| > 0.3% (ranked among those names; the rest at 0), held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 149% / 17% / -77% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.93% / -1.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.06 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.20 | -0.11 |
| residual Sharpe after momentum and reversal | 0.34 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.23 |
| rank IC x 100 | -0.00 | 0.04 |
| IC t-stat | -0.05 | 0.77 |
| P&L t-stat, gross, unsmoothed | 0.71 | -0.30 |
| Sharpe, gross, best-net half-life | 0.13 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.15 |
| best-net half-life | 10 | 10 |
| style R² | 0.25 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.34** | -0.31 | -0.03 | 0.09 |
| unsmoothed (h0) | 0.20 | 0.34 | -0.31 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | -0.22 | 0.08 | -0.05 | -0.01 | -0.39 | 0.03 | -0.27 | 0.02 | 0.22 | 0.27 | 0.31 | 0.25 | -0.20 | 0.25 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.20 | -1.69% | 2.42% | 19.2% |
| 2 | -0.28 | 0.11 | -1.23% | 1.46% | 11.6% |
| 5 | -0.18 | 0.13 | -0.69% | 0.97% | 7.7% |
| 10 | -0.12 | 0.13 | -0.45% | 0.69% | 5.5% |
| 20 | -0.20 | 0.02 | -0.71% | 0.53% | 4.2% |
| 40 | -0.28 | -0.08 | -0.93% | 0.43% | 3.4% |
| 60 | -0.31 | -0.11 | -1.00% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.03 | 0.01 | -0.00 | 0.01 | -0.01 | -0.01 | 0.04 | 0.00 | 0.02 | 0.04 | 0.06 | 0.07 | 0.03 | 0.06 | 0.04 | 0.05 | 0.07 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.86 | 0.21 | 0.86 | 0.21 | 0.20 | -0.12 |
| 2013 | -0.03 | -0.64 | -1.32 | -0.64 | -1.32 | -0.18 | -0.55 |
| 2014 | 0.08 | -0.38 | -1.13 | -0.38 | -1.13 | -0.55 | -0.88 |
| 2015 | -0.16 | 0.42 | -0.06 | 0.42 | -0.06 | -0.08 | -0.34 |
| 2016 | -0.08 | 0.99 | 0.44 | 0.99 | 0.44 | 1.99 | 1.73 |
| 2017 | -0.07 | 0.05 | -0.63 | 0.05 | -0.63 | -0.03 | -0.31 |
| 2018 | 0.14 | -1.24 | -1.87 | -1.24 | -1.87 | -1.00 | -1.26 |
| 2019 | -0.13 | 0.62 | 0.04 | 0.62 | 0.04 | 0.28 | 0.05 |
| 2020 | -0.11 | -0.86 | -1.26 | -0.86 | -1.26 | -0.42 | -0.60 |
| 2021 | 0.41 | 1.78 | 1.32 | 1.78 | 1.32 | 1.11 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 149% of the gross P&L (17% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.82% against 0.97%).
- Against the market: long side 2.65% a year (Sharpe 0.69), short side -1.67% (Sharpe -0.38; positive = its names lagged the market); long share 271%. Raw: long 10.40%, short -9.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -57% | -0.55% | -0.17 | 0.34 |
| mid | 191% | 1.85% | 0.56 | 0.35 |
| high | -34% | -0.33% | -0.12 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | -0.489% | -50.4% | 108 |
| KFY@2004-01-02 | KFY | 0.398% | 40.9% | 237 |
| PRFT@2004-01-02 | PRFT | -0.335% | -34.5% | 422 |
| LE@2014-04-07 | LE | 0.322% | 33.2% | 112 |
| CA@2004-01-02 |  | -0.310% | -32.0% | 1149 |
| COHR@2004-01-02 | COHR | -0.287% | -29.6% | 548 |
| PMTC@2004-01-02 | PTC | -0.272% | -28.0% | 590 |
| COUP@2016-10-06 | COUP | -0.251% | -25.8% | 283 |
| CRUS@2004-01-02 | CRUS | 0.242% | 24.9% | 210 |
| JBL@2004-01-02 | JBL | 0.240% | 24.7% | 584 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.06750 | 72.5% | -4.8962% | -50.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01942 | 134.8% | 2.6181% | 27.0% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.03166 | 57.2% | 1.8107% | 18.7% |  |
| 2016-07-28 | TGI@2004-01-02 | TGI | -0.07491 | -23.9% | 1.7875% | 18.4% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.05739 | -30.2% | 1.7328% | 17.9% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.07453 | -22.4% | 1.6695% | 17.2% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | -0.05947 | 23.6% | -1.4007% | -14.4% |  |
| 2018-08-02 | ESIO@2004-01-02 | ESIO | 0.06364 | 20.4% | 1.2979% | 13.4% |  |
| 2014-02-03 | OVTI@2004-01-02 | OVTI | 0.16216 | -7.6% | -1.2328% | -12.7% |  |
| 2014-10-31 | OPLK@2004-01-02 | OPLK | 0.05548 | 22.0% | 1.2207% | 12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.08 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **10,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
