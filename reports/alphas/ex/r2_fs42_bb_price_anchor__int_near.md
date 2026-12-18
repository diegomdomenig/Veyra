# r2_fs42_bb_price_anchor__int_near

Blend: mean of the cross-sectional ranks of buyback_ttm / mcap and of -|gap|, among anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.16 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.69 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 20% / 11% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.54 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.40 |
| residual Sharpe after momentum and reversal | 1.16 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.51 |
| rank IC x 100 | 0.01 | 0.08 |
| IC t-stat | 0.26 | 1.67 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.25 |
| Sharpe, gross, best-net half-life | 0.71 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.28 |
| best-net half-life | 10 | 10 |
| style R² | 0.25 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.74 | **1.16** | -0.26 | -0.11 | 0.22 |
| unsmoothed (h0) | 0.59 | 1.06 | -0.27 | -0.18 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | -0.13 | 0.04 | -0.02 | 0.05 | -0.44 | 0.15 | -0.26 | -0.08 | 0.19 | 0.17 | 0.20 | 0.19 | -0.18 | 0.25 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.59 | -0.62% | 2.03% | 16.1% |
| 2 | 0.24 | 0.68 | 0.65% | 0.96% | 7.6% |
| 5 | 0.38 | 0.74 | 1.02% | 0.68% | 5.4% |
| 10 | 0.41 | 0.71 | 1.05% | 0.53% | 4.2% |
| 20 | 0.39 | 0.66 | 0.97% | 0.42% | 3.4% |
| 40 | 0.34 | 0.59 | 0.80% | 0.34% | 2.7% |
| 60 | 0.28 | 0.52 | 0.64% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.05 | 0.02 | 0.01 | 0.04 | 0.03 | 0.03 | 0.02 | 0.07 | 0.08 | 0.06 | 0.04 | 0.06 | 0.04 | 0.07 | 0.06 | 0.07 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.92 | 1.51 | 1.74 | 0.66 | 1.93 | 1.59 |
| 2013 | 0.10 | 1.78 | 1.37 | 1.89 | 1.00 | 1.82 | 1.46 |
| 2014 | 0.19 | 0.09 | -0.41 | 0.34 | -0.89 | 0.13 | -0.29 |
| 2015 | -0.15 | -0.26 | -0.70 | -0.42 | -1.49 | -0.19 | -0.57 |
| 2016 | -0.17 | 1.09 | 0.62 | 0.59 | -0.60 | 1.11 | 0.72 |
| 2017 | -0.20 | 0.31 | -0.09 | -0.16 | -1.09 | 0.30 | -0.04 |
| 2018 | -0.09 | -0.56 | -0.91 | -0.87 | -1.73 | -0.76 | -1.06 |
| 2019 | 0.01 | 1.16 | 0.82 | 1.09 | 0.25 | 1.25 | 0.96 |
| 2020 | -0.11 | 0.76 | 0.51 | 0.58 | 0.10 | 0.63 | 0.40 |
| 2021 | 0.21 | 1.17 | 0.90 | 1.28 | 0.61 | 1.07 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.74

- Top 1% of name-days: 57% of the gross P&L (20% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.82% against 1.95%).
- Against the market: long side 1.43% a year (Sharpe 0.55), short side 0.50% (Sharpe 0.21; positive = its names lagged the market); long share 74%. Raw: long 9.31%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.43% | -0.30 | 0.23 |
| mid | 45% | 0.88% | 0.55 | 0.31 |
| high | 77% | 1.50% | 0.84 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UEIC@2004-01-02 | UEIC | -0.154% | -7.9% | 2217 |
| STX@2004-01-02 | STX | 0.142% | 7.3% | 2307 |
| VRTS@2009-01-02 | VRTS | -0.138% | -7.1% | 2179 |
| EDMC@2009-10-02 | EDMC | 0.136% | 7.0% | 147 |
| SIGI@2004-01-02 | SIGI | -0.135% | -6.9% | 2517 |
| ORCL@2004-01-02 | ORCL | 0.125% | 6.4% | 2517 |
| DDS@2004-01-02 | DDS | 0.121% | 6.2% | 1592 |
| QDEL@2004-01-02 | QDEL | 0.111% | 5.7% | 1920 |
| IEX@2004-01-02 | IEX | -0.111% | -5.7% | 2428 |
| MYGN@2004-01-02 | MYGN | 0.110% | 5.6% | 2089 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01808 | 50.4% | 0.9119% | 4.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00862 | -52.5% | 0.4525% | 2.3% |  |
| 2020-03-19 | SHOO@2004-01-02 | SHOO | -0.01400 | 28.6% | -0.4011% | -2.1% |  |
| 2020-03-13 | AVYA@2018-01-17 | AVYA | 0.00972 | 39.2% | 0.3810% | 2.0% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00756 | -48.9% | 0.3699% | 1.9% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00782 | 46.9% | -0.3665% | -1.9% |  |
| 2020-11-09 | WAL@2005-06-30 | WAL | -0.01543 | 23.6% | -0.3647% | -1.9% |  |
| 2021-01-26 | DDS@2004-01-02 | DDS | 0.01837 | 19.8% | 0.3641% | 1.9% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01236 | 29.2% | 0.3609% | 1.9% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.01277 | -28.1% | 0.3593% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 58% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.56% against 1.67%).
- Against the market: long side 1.43% a year (Sharpe 0.52), short side 0.23% (Sharpe 0.09; positive = its names lagged the market); long share 86%. Raw: long 9.31%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.55% | -0.37 | 0.23 |
| mid | 31% | 0.52% | 0.30 | 0.31 |
| high | 102% | 1.70% | 0.89 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ORCL@2004-01-02 | ORCL | 0.172% | 10.3% | 2517 |
| UEIC@2004-01-02 | UEIC | -0.166% | -10.0% | 2004 |
| VRTS@2009-01-02 | VRTS | -0.131% | -7.8% | 1526 |
| CE@2005-01-21 | CE | 0.129% | 7.7% | 1955 |
| EDMC@2009-10-02 | EDMC | 0.129% | 7.7% | 136 |
| COST@2004-01-02 | COST | -0.129% | -7.7% | 1870 |
| EBAY@2004-01-02 | EBAY | 0.116% | 7.0% | 1365 |
| MYGN@2004-01-02 | MYGN | 0.112% | 6.7% | 1018 |
| DDS@2004-01-02 | DDS | 0.111% | 6.7% | 1392 |
| CFR@2004-01-02 | CFR | -0.108% | -6.5% | 1405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.01633 | 50.4% | 0.8239% | 4.9% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.01169 | -52.5% | 0.6139% | 3.7% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00865 | 54.8% | 0.4739% | 2.8% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.01678 | -28.1% | 0.4723% | 2.8% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.01751 | -24.3% | -0.4260% | -2.6% |  |
| 2020-03-10 | CLR@2007-05-15 | CLR | -0.01266 | 33.2% | -0.4203% | -2.5% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.01438 | 29.2% | 0.4199% | 2.5% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.00953 | 41.1% | 0.3919% | 2.4% |  |
| 2020-03-19 | SHOO@2004-01-02 | SHOO | -0.01308 | 28.6% | -0.3748% | -2.2% |  |
| 2018-05-01 | PNR@2004-01-02 | PNR | 0.01116 | -33.4% | -0.3726% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **56,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
