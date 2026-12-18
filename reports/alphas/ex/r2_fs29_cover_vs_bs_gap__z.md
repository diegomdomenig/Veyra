# r2_fs29_cover_vs_bs_gap__z

The main score with a winsorised z transform (the size of X counts, not only its rank).

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.09 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.00 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1002% / 23% / 539% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.19 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -1.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.01 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.07 |
| residual Sharpe after momentum and reversal | 0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.12 |
| rank IC x 100 | -0.17 | 0.05 |
| IC t-stat | -2.19 | 0.80 |
| P&L t-stat, gross, unsmoothed | -0.28 | -0.20 |
| Sharpe, gross, best-net half-life | -0.07 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.06 | **0.09** | -0.30 | 0.02 | 0.18 |
| unsmoothed (h0) | -0.09 | -0.04 | -0.24 | 0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.35 | 0.10 | -0.03 | -0.12 | -0.44 | -0.03 | -0.30 | 0.09 | 0.23 | 0.32 | 0.38 | 0.36 | -0.23 | 0.37 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.09 | -2.85% | 2.20% | 17.4% |
| 2 | -0.52 | -0.11 | -2.05% | 1.36% | 10.8% |
| 5 | -0.41 | -0.07 | -1.43% | 0.94% | 7.5% |
| 10 | -0.37 | -0.08 | -1.18% | 0.67% | 5.3% |
| 20 | -0.33 | -0.09 | -1.05% | 0.51% | 4.0% |
| 40 | -0.27 | -0.06 | -0.87% | 0.42% | 3.4% |
| 60 | -0.27 | -0.07 | -0.85% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.15 | -0.17 | -0.17 | -0.18 | -0.14 | -0.13 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 | -0.14 | -0.16 | -0.14 | -0.14 | -0.16 | -0.12 | -0.14 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.89 | 0.57 | 0.84 | 0.03 | 1.05 | 0.75 |
| 2013 | -0.26 | 0.60 | 0.27 | 0.18 | -0.67 | 0.63 | 0.31 |
| 2014 | -0.13 | -0.03 | -0.31 | 0.30 | -0.56 | -0.09 | -0.35 |
| 2015 | -0.33 | 0.05 | -0.16 | 0.34 | -0.28 | 0.10 | -0.10 |
| 2016 | 0.07 | 1.88 | 1.65 | 0.49 | -0.27 | 2.00 | 1.78 |
| 2017 | 0.02 | -0.82 | -1.06 | -0.30 | -1.22 | -0.89 | -1.12 |
| 2018 | 0.15 | -0.12 | -0.36 | -0.61 | -1.38 | -0.07 | -0.29 |
| 2019 | -0.50 | -0.51 | -0.72 | 0.72 | -0.05 | -0.61 | -0.81 |
| 2020 | -0.05 | -1.41 | -1.56 | -1.97 | -2.45 | -1.56 | -1.71 |
| 2021 | -0.37 | 0.21 | 0.05 | 0.17 | -0.12 | 0.31 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.06

- Top 1% of name-days: 1002% of the gross P&L (23% of the absolute contributions); top 10 names: 539%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against -0.19%).
- Against the market: long side 0.94% a year (Sharpe 0.54), short side -1.14% (Sharpe -0.34; positive = its names lagged the market); long share -465%. Raw: long 8.80%, short -9.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -242% | 0.47% | 0.28 | 0.37 |
| mid | 151% | -0.29% | -0.15 | 0.35 |
| high | 191% | -0.37% | -0.25 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.239% | 122.6% | 2285 |
| WD@2010-12-15 | WD | -0.212% | 108.6% | 1613 |
| PAYC@2014-04-15 | PAYC | -0.195% | 100.1% | 1701 |
| BCEI@2011-12-15 |  | 0.187% | -95.8% | 1519 |
| BLNK@2018-02-14 | BLNK | -0.180% | 92.2% | 336 |
| PTC@2004-01-02 | PAR | -0.161% | 82.6% | 442 |
| PRFT@2004-01-02 | PRFT | -0.134% | 68.9% | 632 |
| ACAD@2004-05-27 | ACAD | -0.125% | 64.2% | 2218 |
| AMRS@2010-09-28 | AMRS | 0.124% | -63.4% | 291 |
| GY@2004-01-02 | AJRD | -0.116% | 59.3% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.01337 | 72.7% | -0.9715% | 49.9% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.01022 | 72.9% | -0.7445% | 38.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00538 | 134.8% | -0.7259% | 37.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00633 | 101.1% | -0.6404% | 32.9% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00798 | 72.4% | -0.5778% | 29.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00273 | 199.7% | 0.5444% | -28.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00484 | 112.2% | -0.5430% | 27.9% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00897 | 59.1% | -0.5304% | 27.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00508 | 103.9% | -0.5276% | 27.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00302 | 168.1% | -0.5076% | 26.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 318% of the gross P&L (25% of the absolute contributions); top 10 names: 425%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.37% against -0.40%).
- Against the market: long side 1.65% a year (Sharpe 0.68), short side -2.05% (Sharpe -0.44; positive = its names lagged the market); long share -418%. Raw: long 9.51%, short -9.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | 0.03% | 0.01 | 0.35 |
| mid | -130% | 0.52% | 0.22 | 0.35 |
| high | 238% | -0.96% | -0.40 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.742% | 184.0% | 1493 |
| CVM@2004-01-02 | CVM | -0.351% | 87.1% | 205 |
| LAKE@2004-01-02 | LAKE | 0.198% | -49.0% | 258 |
| NCMI@2007-02-08 | NCMI | -0.187% | 46.3% | 1300 |
| ACAD@2004-05-27 | ACAD | -0.178% | 44.1% | 1502 |
| BTAI@2018-03-08 | BTAI | -0.152% | 37.6% | 310 |
| AKBA@2014-03-20 | AKBA | -0.150% | 37.3% | 115 |
| AAVL@2014-07-31 | ADVM | -0.150% | 37.2% | 184 |
| PMTC@2004-01-02 | PTC | -0.146% | 36.3% | 1682 |
| BCEI@2011-12-15 |  | 0.146% | -36.3% | 925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02727 | 134.8% | -3.6764% | 91.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.04609 | 72.5% | -3.3431% | 83.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02401 | 92.7% | -2.2262% | 55.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.02597 | 67.9% | -1.7627% | 43.8% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.03008 | -44.3% | 1.3322% | -33.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.02217 | -60.0% | 1.3301% | -33.0% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.04539 | 28.6% | -1.2985% | 32.3% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.05049 | -22.4% | 1.1309% | -28.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01962 | 57.4% | -1.1261% | 28.0% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02142 | 51.1% | -1.0943% | 27.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **9,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
