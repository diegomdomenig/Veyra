# r2_nw19_news_day_momentum__hard

Variant e: main with NMOM over HARD days only (a non-LIST hard corporate article, not earnings).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.13 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.05 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1295% / 18% / 843% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -3.10 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0044 / -3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.14 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.05 | 0.05 |
| residual Sharpe after momentum and reversal | 0.13 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.02 |
| rank IC x 100 | -0.44 | -0.58 |
| IC t-stat | -3.10 | -3.82 |
| P&L t-stat, gross, unsmoothed | -0.16 | 0.14 |
| Sharpe, gross, best-net half-life | 0.05 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.05 | **0.13** | -0.29 | 0.06 | 0.09 |
| unsmoothed (h0) | -0.05 | -0.00 | -0.27 | 0.08 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.04 | 0.02 | 0.02 | -0.03 | 0.15 | -0.26 | -0.03 | -0.15 | -0.08 | 0.17 | 0.15 | 0.10 | 0.13 | -0.05 | 0.13 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.05 | -1.86% | 1.36% | 10.8% |
| 2 | -0.29 | -0.06 | -1.31% | 0.80% | 6.4% |
| 5 | -0.29 | -0.09 | -1.32% | 0.65% | 5.2% |
| 10 | -0.19 | -0.00 | -0.82% | 0.57% | 4.5% |
| 20 | -0.12 | 0.05 | -0.53% | 0.50% | 4.0% |
| 40 | -0.19 | -0.03 | -0.81% | 0.45% | 3.6% |
| 60 | -0.24 | -0.07 | -0.95% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.41 | -0.41 | -0.40 | -0.39 | -0.41 | -0.45 | -0.46 | -0.48 | -0.49 | -0.49 | -0.52 | -0.52 | -0.50 | -0.49 | -0.49 | -0.49 | -0.48 | -0.48 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.63 | -1.19 | -1.45 | -1.17 | -1.76 | -1.19 | -1.45 |
| 2013 | -0.58 | -1.05 | -1.29 | -0.56 | -1.04 | -1.05 | -1.29 |
| 2014 | -0.17 | 1.33 | 1.11 | 0.52 | 0.04 | 1.33 | 1.11 |
| 2015 | -1.02 | -2.09 | -2.28 | -2.44 | -2.86 | -2.09 | -2.28 |
| 2016 | -0.25 | 1.79 | 1.61 | 1.04 | 0.68 | 1.79 | 1.61 |
| 2017 | -0.52 | -1.52 | -1.72 | -1.45 | -1.89 | -1.52 | -1.72 |
| 2018 | -0.49 | -0.42 | -0.61 | -0.25 | -0.65 | -0.42 | -0.61 |
| 2019 | -0.08 | 0.07 | -0.10 | -0.14 | -0.48 | 0.07 | -0.10 |
| 2020 | -0.46 | 1.06 | 0.92 | 1.18 | 0.93 | 1.06 | 0.92 |
| 2021 | -0.20 | 0.75 | 0.60 | 0.61 | 0.37 | 0.75 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.05

- Top 1% of name-days: 1295% of the gross P&L (18% of the absolute contributions); top 10 names: 843%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.19% against 0.22%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 0.36% (Sharpe 0.08; positive = its names lagged the market); long share -8%. Raw: long 7.72%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -379% | -0.84% | -0.47 | 0.11 |
| mid | -317% | -0.71% | -0.26 | 0.26 |
| high | 796% | 1.77% | 0.56 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | 0.394% | 177.1% | 437 |
| VRX@2004-01-02 | BHC | 0.383% | 172.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.379% | 170.2% | 914 |
| CLVS@2011-11-16 | CLVS | -0.364% | -163.6% | 1163 |
| BLNK@2018-02-14 | BLNK | 0.292% | 131.3% | 336 |
| MNK@2013-07-01 | MNK | 0.275% | 123.3% | 1274 |
| VRTX@2004-01-02 | VRTX | 0.249% | 111.9% | 2490 |
| SAGE@2014-07-18 | SAGE | 0.231% | 103.8% | 833 |
| GME@2004-01-02 | GME | 0.229% | 102.8% | 997 |
| BHVN@2017-05-04 | BHVN | -0.192% | -86.1% | 766 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02390 | 98.0% | 2.3420% | 105.3% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01832 | 72.5% | -1.3285% | -59.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.01893 | 69.6% | -1.3182% | -59.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00657 | 193.5% | -1.2704% | -57.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01860 | 64.9% | 1.2066% | 54.3% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.02011 | -59.7% | 1.1998% | 54.0% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.02550 | 40.8% | -1.0401% | -46.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.01201 | -81.2% | 0.9745% | 43.8% | yes |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.01893 | 46.2% | 0.8737% | 39.3% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.01600 | 51.9% | -0.8297% | -37.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -1063% of the gross P&L (18% of the absolute contributions); top 10 names: -648%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.89% against -0.25%).
- Against the market: long side -0.14% a year (Sharpe -0.03), short side 0.05% (Sharpe 0.01; positive = its names lagged the market); long share 160%. Raw: long 7.57%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 428% | -1.06% | -0.60 | 0.10 |
| mid | 470% | -1.16% | -0.44 | 0.24 |
| high | -798% | 1.97% | 0.56 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | 0.464% | -188.0% | 437 |
| NVAX@2004-01-02 | NVAX | 0.433% | -175.6% | 826 |
| VRX@2004-01-02 | BHC | 0.430% | -174.5% | 2517 |
| GME@2004-01-02 | GME | 0.394% | -159.9% | 867 |
| CLVS@2011-11-16 | CLVS | -0.361% | 146.5% | 1003 |
| BLNK@2018-02-14 | BLNK | 0.264% | -107.2% | 336 |
| VIA.B@2004-01-02 | VIAC | -0.245% | 99.1% | 2471 |
| BHVN@2017-05-04 | BHVN | -0.239% | 96.9% | 688 |
| MNK@2013-07-01 | MNK | 0.229% | -92.7% | 1217 |
| IMMU@2004-01-02 |  | 0.228% | -92.4% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02401 | 98.0% | 2.3529% | -95.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01077 | 134.8% | 1.4527% | -59.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.02238 | 64.9% | 1.4520% | -58.9% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.02592 | 40.8% | -1.0572% | 42.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.01274 | -81.2% | 1.0345% | -42.0% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00976 | 103.9% | 1.0139% | -41.2% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.02136 | 46.2% | 0.9860% | -40.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.01570 | 60.6% | 0.9518% | -38.6% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.01382 | 66.3% | 0.9167% | -37.2% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.02058 | 42.9% | 0.8833% | -35.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.72 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **70,359**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
