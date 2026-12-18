# r2_fc12_expected_sue_next__lag4

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15 (FC12 e).

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.82 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.85 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 25% / 23% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.89 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.25 | 0.04 |
| residual Sharpe after momentum and reversal | 0.82 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.90 |
| rank IC x 100 | 0.01 | -0.04 |
| IC t-stat | 0.23 | -0.86 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.12 |
| Sharpe, gross, best-net half-life | 0.82 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.82** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.25 | 0.36 | -0.00 | -0.19 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.02 | 0.01 | -0.03 | 0.00 | 0.00 | 0.01 | -0.12 | 0.06 | 0.04 | 0.05 | -0.05 | 0.09 | -0.02 | 0.04 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.25 | -2.89% | 4.00% | 31.7% |
| 2 | -0.06 | 0.56 | -0.24% | 2.40% | 19.0% |
| 5 | 0.11 | 0.82 | 0.27% | 1.46% | 11.6% |
| 10 | 0.03 | 0.76 | 0.05% | 0.87% | 6.9% |
| 20 | -0.20 | 0.41 | -0.27% | 0.57% | 4.5% |
| 40 | -0.56 | -0.03 | -0.73% | 0.44% | 3.5% |
| 60 | -0.73 | -0.25 | -0.98% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.04 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 | 0.13 | 0.08 | 0.09 | 0.08 | 0.07 | 0.07 | 0.05 | -0.00 | -0.02 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 1.04 | 0.25 | 0.13 | -0.64 | 1.04 | 0.25 |
| 2013 | 0.12 | 0.24 | -0.54 | 0.25 | -0.81 | 0.24 | -0.54 |
| 2014 | -0.15 | -0.38 | -1.14 | -1.29 | -2.16 | -0.38 | -1.14 |
| 2015 | -0.21 | 1.15 | 0.43 | 0.31 | -0.63 | 1.15 | 0.43 |
| 2016 | -0.02 | 2.93 | 2.18 | 1.59 | 0.65 | 2.93 | 2.18 |
| 2017 | 0.01 | 1.63 | 0.80 | 1.26 | 0.47 | 1.63 | 0.80 |
| 2018 | -0.29 | 0.89 | 0.10 | -0.77 | -1.69 | 0.89 | 0.10 |
| 2019 | 0.13 | 1.37 | 0.83 | 0.82 | 0.07 | 1.37 | 0.83 |
| 2020 | 0.44 | -1.26 | -1.83 | -0.80 | -1.31 | -1.26 | -1.83 |
| 2021 | 0.33 | 1.04 | 0.30 | 1.72 | 0.82 | 1.04 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 67% of the gross P&L (25% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.01% against 1.97%).
- Against the market: long side 1.55% a year (Sharpe 0.71), short side 0.44% (Sharpe 0.20; positive = its names lagged the market); long share 78%. Raw: long 9.34%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 1.23% | 0.77 | 0.29 |
| mid | 14% | 0.27% | 0.19 | 0.31 |
| high | 24% | 0.48% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.189% | -9.6% | 1547 |
| SGH@2017-05-24 | SGH | 0.154% | 7.8% | 771 |
| CONN@2004-01-02 | CONN | 0.147% | 7.5% | 1507 |
| LE@2014-04-07 | LE | 0.128% | 6.5% | 1227 |
| KFY@2004-01-02 | KFY | 0.112% | 5.7% | 2043 |
| FRAN@2011-07-22 | FRAN | 0.109% | 5.5% | 1083 |
| RECN@2004-01-02 | RGP | 0.107% | 5.4% | 2077 |
| SCS@2004-01-02 | SCS | -0.105% | -5.3% | 1907 |
| GMCR@2004-01-02 |  | -0.093% | -4.7% | 838 |
| CAG@2004-01-02 | CAG | 0.091% | 4.6% | 2182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00726 | 124.5% | -0.9033% | -4.6% |  |
| 2019-09-25 | CMTL@2004-01-02 | CMTL | 0.04521 | 17.3% | 0.7808% | 4.0% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.02344 | -32.5% | 0.7608% | 3.9% |  |
| 2019-09-25 | SGH@2017-05-24 | SGH | -0.06480 | -11.4% | 0.7406% | 3.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00802 | 85.2% | 0.6835% | 3.5% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.01551 | 43.1% | -0.6679% | -3.4% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.01695 | -33.4% | 0.5664% | 2.9% |  |
| 2015-06-25 | METH@2004-01-09 | MEI | -0.01972 | -27.1% | 0.5353% | 2.7% |  |
| 2013-09-25 | DBRN@2004-01-02 | ASNA | 0.03382 | 15.8% | 0.5351% | 2.7% |  |
| 2019-09-26 | SGH@2017-05-24 | SGH | -0.05404 | -9.8% | 0.5315% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 75% of the gross P&L (29% of the absolute contributions); top 10 names: -75%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.73% against 1.33%).
- Against the market: long side 0.86% a year (Sharpe 0.20), short side 0.49% (Sharpe 0.10; positive = its names lagged the market); long share 64%. Raw: long 8.83%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.56% | 0.17 | 0.26 |
| mid | -39% | -0.52% | -0.16 | 0.28 |
| high | 97% | 1.30% | 0.46 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | -0.346% | -25.9% | 602 |
| FRAN@2011-07-22 | FRAN | 0.337% | 25.3% | 309 |
| CONN@2004-01-02 | CONN | 0.330% | 24.8% | 426 |
| PIR@2004-01-02 | PIR | -0.291% | -21.8% | 221 |
| DSW@2005-06-29 | DBI | -0.288% | -21.6% | 402 |
| KFY@2004-01-02 | KFY | 0.269% | 20.2% | 542 |
| SCS@2004-01-02 | SCS | -0.256% | -19.2% | 374 |
| CIEN@2004-01-02 | CIEN | -0.254% | -19.1% | 582 |
| MJES@2005-01-26 | PTE | -0.254% | -19.0% | 38 |
| MW@2004-01-02 | TLRD | -0.247% | -18.5% | 430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.02702 | 124.5% | -3.3643% | -25.3% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.06140 | -33.4% | 2.0515% | 15.4% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05579 | -34.4% | 1.9165% | 14.4% |  |
| 2020-03-24 | BBBY@2004-01-02 | BBBY | 0.05823 | 28.3% | 1.6452% | 12.4% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | -0.04631 | -32.8% | 1.5204% | 11.4% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.04532 | -32.5% | 1.4709% | 11.0% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.03434 | -39.9% | -1.3700% | -10.3% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.02352 | -57.2% | -1.3448% | -10.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.03071 | 43.1% | -1.3224% | -9.9% |  |
| 2021-03-24 | GME@2004-01-02 | GME | -0.03869 | -33.8% | 1.3072% | 9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.08 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **61,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
