# r2_fc12_expected_sue_next

F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each clipped +-3, all public by the latest release), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 15 (FC12 a).

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.24 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.44 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 25% / 25% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.16 | -0.07 |
| residual Sharpe after momentum and reversal | 0.24 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.24 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.27 | 2.25 |
| P&L t-stat, gross, unsmoothed | 0.45 | -0.19 |
| Sharpe, gross, best-net half-life | 0.45 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.34 |
| best-net half-life | 5 | 5 |
| style R² | 0.18 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.45 | **0.24** | 0.22 | 0.08 | 0.15 |
| unsmoothed (h0) | 0.16 | 0.06 | 0.21 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.02 | -0.01 | 0.01 | -0.03 | 0.32 | -0.12 | 0.04 | 0.13 | -0.13 | -0.13 | 0.02 | -0.03 | 0.19 | 0.18 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.16 | -3.38% | 3.98% | 31.6% |
| 2 | -0.32 | 0.29 | -1.36% | 2.39% | 19.0% |
| 5 | -0.20 | 0.45 | -0.53% | 1.46% | 11.6% |
| 10 | -0.25 | 0.35 | -0.46% | 0.86% | 6.8% |
| 20 | -0.24 | 0.24 | -0.40% | 0.55% | 4.3% |
| 40 | -0.32 | 0.10 | -0.52% | 0.42% | 3.4% |
| 60 | -0.33 | 0.07 | -0.53% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.10 | 0.10 | 0.13 | 0.14 | 0.12 | 0.13 | 0.13 | 0.10 | 0.13 | 0.15 | 0.15 | 0.13 | 0.15 | 0.16 | 0.17 | 0.17 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.76 | 0.86 | 0.11 | -0.90 | 1.76 | 0.86 |
| 2013 | 0.14 | 0.16 | -0.76 | -1.78 | -3.07 | 0.16 | -0.76 |
| 2014 | 0.05 | -0.03 | -0.92 | -0.14 | -1.12 | -0.03 | -0.92 |
| 2015 | 0.36 | 0.75 | 0.10 | 0.01 | -0.72 | 0.75 | 0.10 |
| 2016 | 0.06 | 1.04 | 0.40 | 1.32 | 0.51 | 1.04 | 0.40 |
| 2017 | 0.34 | 0.62 | -0.19 | 1.32 | 0.48 | 0.62 | -0.19 |
| 2018 | -0.11 | 1.39 | 0.69 | 0.75 | -0.02 | 1.39 | 0.69 |
| 2019 | -0.32 | 0.36 | -0.29 | 0.00 | -0.85 | 0.36 | -0.29 |
| 2020 | 0.25 | -0.89 | -1.26 | -1.31 | -1.91 | -0.89 | -1.26 |
| 2021 | 0.27 | 0.66 | 0.00 | 1.19 | 0.36 | 0.66 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.45

- Top 1% of name-days: 49% of the gross P&L (25% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.11% against 1.17%).
- Against the market: long side 0.74% a year (Sharpe 0.31), short side 0.42% (Sharpe 0.20; positive = its names lagged the market); long share 63%. Raw: long 8.53%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.90% | 0.59 | 0.29 |
| mid | 41% | 0.48% | 0.32 | 0.31 |
| high | -18% | -0.21% | -0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.150% | 12.9% | 1921 |
| CTRN@2005-05-18 | CTRN | 0.128% | 10.9% | 1420 |
| LE@2014-04-07 | LE | 0.111% | 9.5% | 1227 |
| SFIX@2017-11-17 | SFIX | -0.109% | -9.3% | 478 |
| KFY@2004-01-02 | KFY | 0.104% | 8.9% | 2043 |
| ANF@2004-01-02 | ANF | -0.093% | -8.0% | 2119 |
| ULTA@2007-10-25 | ULTA | 0.092% | 7.9% | 1949 |
| ASPS@2009-08-10 | ASPS | -0.088% | -7.6% | 1797 |
| AEOS@2004-01-02 | AEO | -0.085% | -7.3% | 2074 |
| CONN@2004-01-02 | CONN | 0.085% | 7.2% | 1507 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.01023 | 85.2% | 0.8711% | 7.5% |  |
| 2017-09-28 | CMTL@2004-01-02 | CMTL | 0.03439 | -17.4% | -0.5985% | -5.1% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.01975 | -29.9% | -0.5911% | -5.1% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.03045 | -19.1% | 0.5821% | 5.0% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.01434 | 39.2% | -0.5626% | -4.8% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01062 | 52.7% | -0.5597% | -4.8% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.01850 | -27.5% | 0.5083% | 4.4% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.01555 | 31.1% | 0.4835% | 4.1% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.01346 | -35.5% | 0.4785% | 4.1% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | 0.02030 | 23.5% | 0.4767% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 57% of the gross P&L (29% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.86% against 0.82%).
- Against the market: long side -0.02% a year (Sharpe -0.00), short side 0.79% (Sharpe 0.18; positive = its names lagged the market); long share -2%. Raw: long 7.97%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 232% | 1.91% | 0.56 | 0.26 |
| mid | -20% | -0.17% | -0.05 | 0.28 |
| high | -112% | -0.92% | -0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.570% | -69.4% | 402 |
| LE@2014-04-07 | LE | 0.377% | 45.8% | 361 |
| ZUMZ@2005-05-06 | ZUMZ | 0.341% | 41.5% | 544 |
| ANF@2004-01-02 | ANF | -0.336% | -40.9% | 623 |
| RAD@2004-01-02 | RAD | 0.297% | 36.1% | 241 |
| KFY@2004-01-02 | KFY | 0.256% | 31.1% | 542 |
| GIII@2004-01-02 | GIII | 0.247% | 30.1% | 522 |
| FL@2004-01-02 | FL | -0.246% | -29.9% | 590 |
| ADXS@2013-10-17 | ADXS | -0.243% | -29.6% | 150 |
| MOV@2004-01-02 | MOV | -0.243% | -29.5% | 490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-11 | PLAB@2004-01-02 | PLAB | -0.08722 | 20.4% | -1.7764% | -21.6% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.05874 | -29.8% | 1.7529% | 21.4% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05064 | -34.4% | 1.7393% | 21.2% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.04088 | -39.9% | -1.6310% | -19.9% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.04924 | -33.0% | -1.6263% | -19.8% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.05845 | -27.5% | 1.6063% | 19.6% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.04863 | -31.4% | -1.5282% | -18.6% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.03568 | 39.2% | -1.4001% | -17.1% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.04366 | 31.1% | 1.3574% | 16.5% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.05104 | 26.4% | 1.3495% | 16.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.12 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **61,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
