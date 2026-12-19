# r2_fc82_early_reporter_nowcast__news_mkt

__news (N minus the same peers' previous-quarter surprises, FC82 d); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.66 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.62 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 38% / 49% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 19.3% |
| cost-model cost a year | 11.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.04% / 0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.90.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.24 | 0.29 |
| residual Sharpe after momentum and reversal | 0.66 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.71 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.22 | 0.40 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.98 |
| Sharpe, gross, best-net half-life | 0.63 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.23 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.63 | **0.66** | 0.03 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.24 | 0.31 | 0.04 | -0.16 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.03 | 0.03 | -0.01 | 0.02 | 0.02 | 0.06 | 0.08 | -0.02 | -0.02 | 0.03 | 0.02 | -0.05 | 0.04 | -0.04 | 0.03 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.24 | -2.48% | 3.73% | 29.6% |
| 2 | 0.09 | 0.63 | 0.45% | 2.43% | 19.3% |
| 5 | 0.02 | 0.59 | 0.08% | 1.80% | 14.3% |
| 10 | -0.16 | 0.39 | -0.47% | 1.35% | 10.7% |
| 20 | -0.36 | 0.02 | -0.86% | 0.67% | 5.3% |
| 40 | -0.31 | 0.02 | -0.73% | 0.52% | 4.1% |
| 60 | -0.25 | 0.06 | -0.58% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.07 | 0.02 | 0.07 | 0.08 | 0.07 | 0.05 | -0.01 | 0.05 | 0.02 | 0.05 | 0.06 | 0.14 | 0.07 | 0.15 | 0.12 | 0.07 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.89 | -2.52 | -1.93 | -2.75 | -1.89 | -2.52 |
| 2013 | 0.15 | 0.43 | -0.30 | 0.54 | -0.37 | 0.43 | -0.30 |
| 2014 | -0.21 | 1.26 | 0.65 | -0.09 | -0.89 | 1.26 | 0.65 |
| 2015 | 0.09 | -0.15 | -0.69 | 0.37 | -0.37 | -0.15 | -0.69 |
| 2016 | 0.14 | 2.07 | 1.50 | 1.71 | 0.97 | 2.07 | 1.50 |
| 2017 | -0.36 | 0.53 | -0.10 | 0.10 | -0.71 | 0.53 | -0.10 |
| 2018 | 0.11 | 0.88 | 0.34 | -0.18 | -0.85 | 0.88 | 0.34 |
| 2019 | 0.25 | 1.11 | 0.60 | 0.47 | -0.06 | 1.11 | 0.60 |
| 2020 | 0.42 | 0.62 | 0.25 | -0.37 | -0.84 | 0.62 | 0.25 |
| 2021 | -0.17 | 0.86 | 0.37 | 1.41 | 0.80 | 0.86 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.63

- Top 1% of name-days: 108% of the gross P&L (38% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.93% against 3.06%).
- Against the market: long side 3.04% a year (Sharpe 0.75), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.44%, short -5.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.90% | 0.33 | 0.24 |
| mid | 40% | 1.22% | 0.39 | 0.23 |
| high | 31% | 0.94% | 0.35 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.445% | 14.5% | 1259 |
| PIR@2004-01-02 | PIR | 0.349% | 11.4% | 424 |
| FNSR@2004-01-02 | FNSR | 0.304% | 9.9% | 925 |
| GES@2004-01-02 | GES | -0.254% | -8.3% | 1402 |
| METH@2004-01-09 | MEI | -0.207% | -6.8% | 1196 |
| GCO@2004-01-02 | GCO | 0.201% | 6.6% | 751 |
| CONN@2004-01-02 | CONN | 0.187% | 6.1% | 982 |
| MW@2004-01-02 | TLRD | 0.167% | 5.5% | 596 |
| EXPR@2010-05-13 | EXPR | 0.162% | 5.3% | 502 |
| AIR@2004-01-02 | AIR | 0.157% | 5.1% | 122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.03132 | 124.5% | -3.8989% | -12.8% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.04302 | 57.1% | 2.4579% | 8.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03097 | 76.6% | 2.3717% | 7.8% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.03759 | 52.7% | 1.9810% | 6.5% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | 0.03147 | -41.1% | -1.2937% | -4.2% |  |
| 2021-03-24 | GME@2004-01-02 | GME | 0.03757 | -33.8% | -1.2694% | -4.2% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.03415 | 36.4% | 1.2443% | 4.1% |  |
| 2020-03-23 | PLAY@2014-10-10 | PLAY | 0.04302 | 28.4% | 1.2196% | 4.0% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.02706 | 44.8% | 1.2110% | 4.0% |  |
| 2018-06-12 | LE@2014-04-07 | LE | -0.04421 | 27.2% | -1.2039% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 102% of the gross P&L (24% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.53% against 1.42%).
- Against the market: long side 1.43% a year (Sharpe 0.31), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 5.02%, short -3.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.48% | 0.15 | 0.21 |
| mid | 23% | 0.32% | 0.09 | 0.21 |
| high | 43% | 0.61% | 0.20 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.402% | 28.3% | 880 |
| GES@2004-01-02 | GES | -0.321% | -22.6% | 988 |
| PIR@2004-01-02 | PIR | 0.281% | 19.8% | 265 |
| KMX@2004-01-02 | KMX | 0.275% | 19.4% | 239 |
| METH@2004-01-09 | MEI | -0.235% | -16.6% | 890 |
| AVAV@2007-01-23 | AVAV | 0.232% | 16.4% | 1095 |
| WGO@2004-01-02 | WGO | -0.231% | -16.3% | 33 |
| ZUMZ@2005-05-06 | ZUMZ | 0.223% | 15.8% | 479 |
| FNSR@2004-01-02 | FNSR | 0.221% | 15.6% | 732 |
| BBBY@2004-01-02 | BBBY | 0.221% | 15.6% | 610 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.04492 | 124.5% | -5.5923% | -39.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.04370 | 76.6% | 3.3470% | 23.6% |  |
| 2018-06-12 | LE@2014-04-07 | LE | -0.07961 | 27.2% | -2.1680% | -15.3% |  |
| 2020-03-23 | PLAY@2014-10-10 | PLAY | 0.06960 | 28.4% | 1.9733% | 13.9% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02858 | 62.1% | 1.7747% | 12.5% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.04864 | 36.4% | 1.7723% | 12.5% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | 0.04122 | -41.1% | -1.6942% | -12.0% |  |
| 2020-03-18 | WGO@2004-01-02 | WGO | 0.05983 | -27.6% | -1.6511% | -11.7% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.03581 | -45.7% | -1.6380% | -11.6% |  |
| 2020-03-18 | ADUS@2009-10-28 | ADUS | -0.04560 | 35.5% | -1.6175% | -11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.02 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **90,239**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
