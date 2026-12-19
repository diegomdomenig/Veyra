# r2_nw73_stale_news_fade__body

As main with body text: overlap of title + teaser + body tokens where the article has a body, title + teaser otherwise (variant e).

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.05 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.20 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 25% / -74% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / 0.20% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.21 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.06 | 0.06 |
| residual Sharpe after momentum and reversal | -0.05 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.22 |
| rank IC x 100 | 0.04 | 0.09 |
| IC t-stat | 0.78 | 1.52 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.19 |
| Sharpe, gross, best-net half-life | 0.10 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.21 | **-0.05** | -0.12 | 0.29 | 0.25 |
| unsmoothed (h0) | 0.06 | -0.35 | -0.03 | 0.59 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | 0.02 | -0.12 | 0.06 | 0.13 | -0.49 | -0.21 | -0.22 | -0.23 | 0.26 | 0.29 | 0.20 | 0.23 | -0.19 | 0.42 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 0.06 | -9.72% | 9.76% | 77.5% |
| 2 | -1.51 | -0.05 | -5.14% | 4.71% | 37.4% |
| 5 | -1.01 | 0.11 | -2.77% | 2.81% | 22.3% |
| 10 | -0.64 | 0.21 | -1.53% | 1.80% | 14.2% |
| 20 | -0.44 | 0.20 | -0.97% | 1.16% | 9.2% |
| 40 | -0.39 | 0.11 | -0.83% | 0.81% | 6.4% |
| 60 | -0.34 | 0.10 | -0.73% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | -0.00 | 0.02 | -0.01 | -0.02 | 0.07 | 0.08 | 0.07 | -0.01 | -0.03 | -0.06 | -0.05 | -0.04 | -0.03 | -0.06 | -0.04 | -0.08 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.17 | -0.97 | 0.40 | -1.99 | -0.03 | -0.55 |
| 2013 | -0.10 | -0.22 | -1.37 | -0.18 | -3.39 | -0.58 | -1.10 |
| 2014 | 0.12 | 0.42 | -0.64 | -1.15 | -4.14 | 0.31 | -0.24 |
| 2015 | -0.13 | -1.03 | -1.94 | 0.07 | -2.07 | -1.18 | -1.64 |
| 2016 | 0.10 | 1.64 | 0.72 | 0.77 | -1.41 | 2.87 | 2.39 |
| 2017 | 0.09 | -1.30 | -2.23 | -1.09 | -3.47 | -2.43 | -2.92 |
| 2018 | -0.02 | -0.11 | -1.13 | -0.44 | -3.22 | -0.06 | -0.52 |
| 2019 | 0.18 | 0.82 | -0.12 | 0.36 | -2.13 | 0.76 | 0.27 |
| 2020 | 0.17 | 0.99 | 0.50 | 1.52 | 0.16 | 0.93 | 0.64 |
| 2021 | 0.10 | 0.05 | -0.79 | -0.89 | -2.78 | -0.39 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.21

- Top 1% of name-days: 103% of the gross P&L (25% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.46% against 0.51%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side 0.37% (Sharpe 0.20; positive = its names lagged the market); long share 26%. Raw: long 8.00%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.11% | -0.11 | 0.18 |
| mid | -47% | -0.24% | -0.19 | 0.30 |
| high | 168% | 0.87% | 0.57 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.089% | -17.2% | 650 |
| MDCO@2004-01-02 |  | -0.066% | -12.9% | 2034 |
| OIS@2004-01-02 | OIS | -0.064% | -12.4% | 2075 |
| TDSC@2004-01-02 | DDD | -0.063% | -12.2% | 2434 |
| MMR@2004-01-02 |  | 0.061% | 11.8% | 375 |
| MRNA@2018-12-07 | MRNA | -0.057% | -11.1% | 523 |
| HLF@2004-12-16 | HLF | 0.053% | 10.3% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.051% | -10.0% | 1838 |
| SABR@2014-04-17 | SABR | -0.051% | -10.0% | 1670 |
| MRTX@2013-07-15 | MRTX | -0.051% | -10.0% | 1002 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00636 | 87.0% | 0.5537% | 10.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00972 | 51.7% | 0.5028% | 9.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00667 | 74.6% | 0.4976% | 9.7% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.02065 | -21.1% | -0.4346% | -8.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00448 | -82.8% | 0.3711% | 7.2% | yes |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00709 | 51.7% | -0.3665% | -7.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | -0.03060 | 11.2% | -0.3421% | -6.7% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00801 | 41.7% | -0.3338% | -6.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00347 | 85.8% | 0.2980% | 5.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00402 | 71.9% | 0.2889% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 136% of the gross P&L (16% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.07% against 0.29%).
- Against the market: long side -0.17% a year (Sharpe -0.05), short side 0.43% (Sharpe 0.12; positive = its names lagged the market); long share -63%. Raw: long 7.70%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -71% | -0.21% | -0.10 | 0.15 |
| mid | 10% | 0.03% | 0.01 | 0.27 |
| high | 161% | 0.47% | 0.15 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | 0.188% | 64.3% | 151 |
| GBT@2015-08-12 | GBT | 0.182% | 62.3% | 254 |
| SQ@2015-11-19 | SQ | -0.180% | -61.6% | 548 |
| AMC@2013-12-18 | AMC | -0.175% | -59.9% | 340 |
| INSY@2013-05-02 | INSY | -0.174% | -59.5% | 252 |
| VVUS@2004-01-02 | VVUS | 0.155% | 53.2% | 190 |
| TLRY@2018-07-19 | TLRY | 0.154% | 52.6% | 109 |
| FB@2012-05-18 | FB | 0.139% | 47.5% | 1603 |
| SGMO@2004-01-02 | SGMO | 0.130% | 44.4% | 218 |
| JCP@2004-01-02 | JCP | -0.130% | -44.4% | 564 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.02183 | 77.5% | 1.6926% | 58.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01465 | 95.2% | -1.3951% | -47.8% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.02079 | -54.2% | -1.1260% | -38.6% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.01988 | -50.7% | 1.0082% | 34.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01573 | -61.9% | -0.9746% | -33.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01319 | 73.9% | 0.9742% | 33.4% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01885 | 51.7% | -0.9741% | -33.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.01691 | 57.0% | 0.9637% | 33.0% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01816 | -49.7% | 0.9021% | 30.9% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | 0.02102 | -41.2% | -0.8670% | -29.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **83,561**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
