# r2_fc82_early_reporter_nowcast__k10_mkt

The main with the 10 nearest peers (plateau); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.55 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.73 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 23% / 15% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.93 |
| IC t-stat (Newey-West, 10 lags) | 4.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0154 / 4.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 58% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.90.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.41 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.59 | 0.39 |
| residual Sharpe after momentum and reversal | 0.55 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.46 |
| rank IC x 100 | 0.40 | 0.37 |
| IC t-stat | 4.97 | 3.89 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.34 |
| Sharpe, gross, best-net half-life | 0.48 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.47 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.68 | **0.55** | 0.29 | -0.02 | 0.19 |
| unsmoothed (h0) | 0.59 | 0.63 | 0.23 | -0.24 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.16 | 0.08 | -0.06 | 0.09 | 0.46 | 0.00 | 0.47 | 0.02 | -0.42 | -0.37 | -0.31 | -0.29 | 0.39 | 0.47 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.59 | 0.62% | 3.31% | 26.3% |
| 2 | 0.14 | 0.55 | 0.78% | 2.20% | 17.5% |
| 5 | 0.09 | 0.53 | 0.36% | 1.71% | 13.6% |
| 10 | 0.24 | 0.68 | 0.92% | 1.45% | 11.5% |
| 20 | 0.28 | 0.50 | 0.99% | 0.54% | 4.3% |
| 40 | 0.29 | 0.48 | 1.00% | 0.40% | 3.2% |
| 60 | 0.25 | 0.43 | 0.88% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.24 | 0.20 | 0.27 | 0.18 | 0.15 | 0.13 | 0.13 | 0.12 | 0.11 | 0.14 | 0.16 | 0.13 | 0.22 | 0.25 | 0.23 | 0.13 | 0.10 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.02 | 0.40 | 1.09 | 0.34 | 1.59 | 1.31 |
| 2013 | -0.01 | -0.93 | -1.57 | -0.44 | -1.22 | -0.54 | -0.85 |
| 2014 | 0.48 | -0.06 | -0.65 | 0.37 | -0.33 | 0.09 | -0.23 |
| 2015 | 0.26 | 0.54 | 0.17 | 0.31 | -0.23 | 0.95 | 0.78 |
| 2016 | 0.17 | -0.85 | -1.26 | 0.96 | 0.40 | -1.80 | -1.96 |
| 2017 | 0.56 | 2.40 | 1.89 | 2.04 | 1.46 | 2.47 | 2.26 |
| 2018 | 0.69 | 1.82 | 1.27 | 1.86 | 1.09 | 2.83 | 2.62 |
| 2019 | 0.74 | 0.68 | 0.28 | 0.79 | 0.27 | 0.15 | -0.05 |
| 2020 | 0.64 | 1.36 | 1.03 | -0.08 | -0.34 | 1.09 | 0.95 |
| 2021 | 0.07 | 0.52 | 0.10 | 0.61 | 0.06 | -1.10 | -1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.68

- Top 1% of name-days: 33% of the gross P&L (23% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.72% against 2.59%).
- Against the market: long side 2.09% a year (Sharpe 0.77), short side 0.49% (Sharpe 0.20; positive = its names lagged the market); long share 81%. Raw: long 8.71%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.39% | 0.22 | 0.27 |
| mid | 28% | 0.72% | 0.38 | 0.30 |
| high | 57% | 1.48% | 0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.181% | -7.0% | 425 |
| CMTL@2004-01-02 | CMTL | 0.139% | 5.4% | 1882 |
| LINTA@2006-05-10 | QRTEA | 0.120% | 4.7% | 686 |
| STRP@2013-08-01 |  | 0.115% | 4.5% | 287 |
| DE@2004-01-02 | DE | -0.110% | -4.3% | 2139 |
| KMRT@2004-01-02 | SHLD | 0.108% | 4.2% | 1150 |
| JOYG@2004-01-02 |  | 0.104% | 4.0% | 1101 |
| AMBA@2012-10-10 | AMBA | -0.102% | -4.0% | 1517 |
| MDB@2017-10-19 | MDB | 0.102% | 3.9% | 434 |
| BBBY@2004-01-02 | BBBY | 0.100% | 3.9% | 1341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00850 | 124.5% | -1.0580% | -4.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00540 | 151.2% | 0.8159% | 3.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.01399 | -57.2% | -0.7996% | -3.1% |  |
| 2018-01-22 | SANM@2004-01-02 | SANM | -0.03072 | -23.6% | 0.7235% | 2.8% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.01719 | 41.7% | 0.7172% | 2.8% |  |
| 2021-01-26 | LINTA@2006-05-10 | QRTEA | 0.07317 | 7.1% | 0.5175% | 2.0% |  |
| 2019-06-13 | RRGB@2004-01-02 | RRGB | 0.01584 | 31.5% | 0.4989% | 1.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00638 | 76.3% | -0.4871% | -1.9% |  |
| 2019-01-29 | SANM@2004-01-02 | SANM | 0.02816 | 16.9% | 0.4754% | 1.8% |  |
| 2019-10-23 | WGO@2004-01-02 | WGO | 0.02857 | 15.2% | 0.4345% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 9% of the gross P&L (23% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 4.72% against 4.07%).
- Against the market: long side 2.41% a year (Sharpe 0.51), short side 1.66% (Sharpe 0.30; positive = its names lagged the market); long share 59%. Raw: long 6.69%, short -2.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.35% | 0.41 | 0.18 |
| mid | -3% | -0.12% | -0.03 | 0.19 |
| high | 70% | 2.84% | 0.94 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.632% | -15.5% | 201 |
| GES@2004-01-02 | GES | -0.371% | -9.1% | 932 |
| GEF@2004-01-02 | GEF | -0.313% | -7.7% | 1042 |
| MW@2004-01-02 | TLRD | -0.285% | -7.0% | 315 |
| CONN@2004-01-02 | CONN | -0.276% | -6.8% | 693 |
| PVH@2004-01-02 | PVH | 0.237% | 5.8% | 941 |
| DSW@2005-06-29 | DBI | -0.231% | -5.7% | 28 |
| FRAN@2011-07-22 | FRAN | -0.216% | -5.3% | 213 |
| ULTA@2007-10-25 | ULTA | 0.209% | 5.1% | 841 |
| AIR@2004-01-02 | AIR | 0.209% | 5.1% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.06601 | 124.5% | -8.2171% | -20.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.04512 | -57.2% | -2.5796% | -6.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03128 | 76.6% | 2.3956% | 5.9% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.05683 | -38.1% | 2.1635% | 5.3% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03091 | 62.1% | 1.9195% | 4.7% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.02267 | 69.1% | -1.5666% | -3.8% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.03956 | 37.8% | 1.4970% | 3.7% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.04129 | -34.4% | 1.4182% | 3.5% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.03334 | -40.8% | -1.3603% | -3.3% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.03822 | -34.8% | -1.3302% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.32 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **90,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
