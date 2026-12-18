# r2_nw8_soft_news_reversal__promo_up_h10_vsall

Variant b on the up leg: minus z[k] of PROMO rises (z[k] >= 1; every non-LIST article promotional), decayed over 10, against every other name at 0, live from 10 event names (event study: promotional rises revert over k+2..11).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.55 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.63 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -119% / 32% / -11% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 1.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.57 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.07 | 0.03 |
| residual Sharpe after momentum and reversal | 0.55 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.60 |
| rank IC x 100 | 0.37 | 0.04 |
| IC t-stat | 1.14 | 0.16 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.08 |
| Sharpe, gross, best-net half-life | 0.61 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.61 | **0.55** | 0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.07 | -0.03 | 0.04 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.10 | 0.07 | -0.03 | -0.13 | 0.02 | -0.07 | 0.07 | 0.04 | -0.02 | 0.04 | 0.02 | 0.05 | 0.05 | 0.05 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.07 | -1.66% | 1.77% | 14.1% |
| 2 | -0.31 | 0.12 | -0.91% | 1.15% | 9.1% |
| 5 | -0.02 | 0.37 | -0.04% | 0.85% | 6.7% |
| 10 | 0.15 | 0.49 | 0.32% | 0.60% | 4.7% |
| 20 | 0.30 | 0.61 | 0.62% | 0.45% | 3.6% |
| 40 | 0.21 | 0.49 | 0.40% | 0.35% | 2.8% |
| 60 | 0.13 | 0.40 | 0.25% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.24 | 0.16 | 0.24 | 0.58 | 0.51 | 0.51 | 0.44 | 0.39 | 0.46 | 0.42 | 0.10 | 0.30 | 0.17 | 0.16 | -0.09 | 0.04 | 0.14 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 1.06 | 0.61 | 2.37 | 1.42 | 1.06 | 0.61 |
| 2013 | 0.56 | -0.78 | -1.25 | 0.28 | -0.88 | -0.78 | -1.25 |
| 2014 | 0.60 | 0.33 | -0.18 | -1.31 | -2.63 | 0.33 | -0.18 |
| 2015 | 0.39 | 1.64 | 1.18 | 0.38 | -0.62 | 1.64 | 1.18 |
| 2016 | 1.49 | 0.79 | 0.65 | -1.43 | -1.54 | 0.79 | 0.65 |
| 2017 | -3.22 | -0.23 | -0.56 | -0.39 | -1.24 | -0.23 | -0.56 |
| 2018 | -0.48 | 0.61 | 0.33 | 1.00 | 0.40 | 0.61 | 0.33 |
| 2019 | 11.53 | 1.11 | 1.01 | -0.39 | -1.71 | 1.11 | 1.01 |
| 2020 | 2.44 | 0.98 | 0.78 | 0.32 | -0.20 | 0.98 | 0.78 |
| 2021 | 0.03 | 0.44 | 0.16 | -0.60 | -1.07 | 0.44 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.61

- Top 1% of name-days: -119% of the gross P&L (32% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.22% against 1.24%).
- Against the market: long side 0.08% a year (Sharpe 0.07), short side 1.16% (Sharpe 0.52; positive = its names lagged the market); long share 7%. Raw: long 6.05%, short -4.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.29% | -0.28 | 0.14 |
| mid | 52% | 0.64% | 0.50 | 0.18 |
| high | 72% | 0.89% | 0.53 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 | TSRO | 0.126% | 10.1% | 955 |
| FN@2010-06-25 | FN | 0.107% | 8.6% | 1688 |
| ETSY@2015-04-16 | ETSY | -0.105% | -8.5% | 662 |
| LGVW@2020-07-13 | BFLY | 0.097% | 7.8% | 127 |
| FSLR@2006-11-17 | FSLR | -0.093% | -7.5% | 1688 |
| LYFT@2019-03-29 | LYFT | -0.091% | -7.3% | 329 |
| PCR@2004-01-02 | TPC | -0.090% | -7.2% | 1688 |
| OSTK@2004-01-02 | OSTK | -0.083% | -6.7% | 1613 |
| C@2004-01-02 | C | -0.083% | -6.7% | 1688 |
| SWB@2004-01-02 | AOBC | 0.077% | 6.2% | 1289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-05 | MYGN@2004-01-02 | MYGN | -0.03038 | -40.4% | 1.2266% | 9.9% |  |
| 2018-01-31 | BLCM@2014-12-18 | BLCM | -0.03036 | -25.9% | 0.7849% | 6.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00465 | 134.8% | -0.6268% | -5.1% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.01293 | 45.5% | -0.5886% | -4.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01270 | 43.4% | -0.5516% | -4.4% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00935 | 55.5% | -0.5187% | -4.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00519 | -92.8% | 0.4818% | 3.9% | yes |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | -0.01293 | -36.4% | 0.4706% | 3.8% |  |
| 2016-02-02 | HRS@2004-01-02 | HRS | -0.04296 | -9.8% | 0.4201% | 3.4% |  |
| 2016-03-01 | PCR@2004-01-02 | TPC | -0.04115 | 10.0% | -0.4096% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -741% of the gross P&L (48% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.40% against 0.21%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side 0.21% (Sharpe 0.07; positive = its names lagged the market); long share 10%. Raw: long 3.28%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.11% | -0.09 | 0.09 |
| mid | 454% | 0.96% | 0.63 | 0.11 |
| high | -302% | -0.64% | -0.25 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.417% | -196.9% | 984 |
| GMCR@2004-01-02 | GMCR | 0.136% | 64.0% | 654 |
| BLCM@2014-12-18 | BLCM | 0.135% | 63.8% | 82 |
| IPOA@2017-09-29 | SPCE | -0.125% | -59.2% | 251 |
| TTS@2012-08-22 | TTS | 0.124% | 58.7% | 477 |
| FCEL@2004-01-02 | FCEL | -0.123% | -58.0% | 237 |
| BBBY@2004-01-02 | BBBY | -0.120% | -56.7% | 986 |
| TLRY@2018-07-19 | TLRY | 0.113% | 53.3% | 253 |
| CHK@2004-01-02 | CHK | 0.112% | 53.0% | 658 |
| SNAP@2017-03-02 | SNAP | -0.110% | -52.0% | 303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01456 | 134.8% | -1.9635% | -92.8% |  |
| 2013-11-14 | TTS@2012-08-22 | TTS | -0.04028 | -39.0% | 1.5690% | 74.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01577 | 92.7% | -1.4624% | -69.1% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | -0.03198 | -43.3% | 1.3843% | 65.4% |  |
| 2018-01-31 | BLCM@2014-12-18 | BLCM | -0.04301 | -25.9% | 1.1121% | 52.6% |  |
| 2021-06-09 | CLNE@2007-05-25 | CLNE | -0.03389 | 31.5% | -1.0681% | -50.5% |  |
| 2021-01-06 | CHNG@2019-06-27 | CHNG | -0.03439 | 30.0% | -1.0331% | -48.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01431 | 67.9% | -0.9712% | -45.9% |  |
| 2012-07-10 | QSC@2004-01-02 | QCOR | -0.03941 | -21.8% | 0.8593% | 40.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01554 | 51.1% | -0.7937% | -37.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.43 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **65,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
