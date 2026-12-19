# r2_an57_bk_skill_rc__ctrl_bot

Doubt contrast: the bottom half of brokers followed, x = a * max(0, 1 - 2p), DECAY 42.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.60 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.75 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 19% / 7% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.73% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.75 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.08 |
| residual Sharpe after momentum and reversal | 0.60 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.76 |
| rank IC x 100 | 0.04 | 0.10 |
| IC t-stat | 0.92 | 2.05 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.28 |
| Sharpe, gross, best-net half-life | 0.78 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.60** | 0.12 | 0.06 | 0.11 |
| unsmoothed (h0) | -0.08 | -0.14 | 0.10 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.03 | 0.02 | 0.04 | 0.05 | -0.10 | 0.29 | -0.18 | 0.10 | 0.03 | -0.17 | -0.04 | -0.06 | -0.06 | 0.12 | 0.17 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.08 | -2.19% | 1.73% | 13.8% |
| 2 | -0.73 | -0.14 | -1.83% | 1.23% | 9.7% |
| 5 | -0.53 | -0.01 | -1.26% | 0.98% | 7.8% |
| 10 | -0.25 | 0.22 | -0.55% | 0.79% | 6.3% |
| 20 | 0.05 | 0.48 | 0.10% | 0.61% | 4.8% |
| 40 | 0.31 | 0.70 | 0.57% | 0.47% | 3.7% |
| 60 | 0.41 | 0.78 | 0.73% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.05 | 0.06 | 0.07 | 0.07 | 0.10 | 0.08 | 0.06 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.06 | 0.07 | 0.08 | 0.08 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.93 | 1.51 | 0.30 | -0.56 | 1.93 | 1.51 |
| 2013 | 0.41 | 3.58 | 3.10 | 2.36 | 1.47 | 3.58 | 3.10 |
| 2014 | 0.10 | 0.14 | -0.26 | -0.12 | -0.87 | 0.14 | -0.26 |
| 2015 | -0.11 | 0.59 | 0.16 | -0.43 | -1.37 | 0.59 | 0.16 |
| 2016 | -0.06 | -0.69 | -1.08 | -0.77 | -1.53 | -0.69 | -1.08 |
| 2017 | 0.02 | 0.03 | -0.40 | 0.12 | -0.82 | 0.03 | -0.40 |
| 2018 | 0.07 | 0.35 | -0.11 | -0.50 | -1.41 | 0.35 | -0.11 |
| 2019 | 0.19 | 1.20 | 0.77 | 1.15 | 0.31 | 1.20 | 0.77 |
| 2020 | -0.15 | -0.18 | -0.45 | -1.31 | -1.87 | -0.18 | -0.45 |
| 2021 | -0.00 | 1.90 | 1.62 | -0.45 | -0.98 | 1.90 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -3% of the gross P&L (19% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.30% against 1.39%).
- Against the market: long side 0.62% a year (Sharpe 0.44), short side 0.73% (Sharpe 0.49; positive = its names lagged the market); long share 46%. Raw: long 8.49%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.50% | 0.62 | 0.17 |
| mid | 27% | 0.38% | 0.36 | 0.31 |
| high | 37% | 0.52% | 0.39 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.228% | 16.4% | 464 |
| BLNK@2018-02-14 | BLNK | -0.115% | -8.2% | 336 |
| SOLR@2008-07-24 |  | 0.105% | 7.6% | 368 |
| GPRO@2014-06-26 | GPRO | -0.096% | -6.9% | 1041 |
| MWK@2019-06-12 | ATER | -0.063% | -4.6% | 169 |
| APHA@2018-11-02 |  | -0.061% | -4.4% | 102 |
| SM@2004-01-02 | SM | 0.052% | 3.8% | 2307 |
| AKS@2004-01-02 | AKS | 0.049% | 3.5% | 858 |
| MRO@2004-01-02 | MRO | 0.048% | 3.5% | 2431 |
| PACB@2010-10-27 | PACB | -0.048% | -3.4% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00822 | 62.5% | 0.5137% | 3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00496 | -92.8% | 0.4604% | 3.3% | yes |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00409 | 71.9% | 0.2942% | 2.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00505 | -55.0% | 0.2780% | 2.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00349 | 78.6% | -0.2747% | -2.0% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00416 | 65.0% | -0.2703% | -1.9% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01064 | 25.0% | 0.2660% | 1.9% |  |
| 2020-05-11 | NVAX@2004-01-02 | NVAX | 0.00839 | 30.8% | 0.2583% | 1.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00495 | -51.9% | 0.2568% | 1.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00499 | 51.2% | -0.2558% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 569% of the gross P&L (13% of the absolute contributions); top 10 names: -162%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against -0.21%).
- Against the market: long side 0.46% a year (Sharpe 0.22), short side -0.69% (Sharpe -0.30; positive = its names lagged the market); long share -200%. Raw: long 8.34%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.07% | -0.06 | 0.15 |
| mid | -217% | 0.45% | 0.29 | 0.30 |
| high | 281% | -0.58% | -0.30 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWK@2019-06-12 | ATER | -0.131% | 63.9% | 65 |
| TLRY@2018-07-19 | TLRY | 0.117% | -57.0% | 150 |
| AA@2004-01-02 | HWM | 0.094% | -45.6% | 936 |
| RIG@2004-01-02 | RIG | 0.089% | -43.2% | 986 |
| X@2004-01-02 | X | -0.089% | 43.1% | 1306 |
| TWTR@2013-11-07 | TWTR | 0.087% | -42.2% | 1148 |
| AMC@2013-12-18 | AMC | -0.086% | 41.6% | 247 |
| SOLR@2008-07-24 |  | 0.085% | -41.1% | 191 |
| NFLX@2004-01-02 | NFLX | 0.084% | -41.1% | 1215 |
| PLUG@2004-01-02 | PLUG | 0.082% | -40.0% | 159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00897 | 95.2% | -0.8538% | 41.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00650 | 112.4% | 0.7303% | -35.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00981 | -59.5% | -0.5841% | 28.4% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00813 | 70.5% | -0.5732% | 27.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00704 | 74.6% | -0.5251% | 25.6% |  |
| 2021-10-18 | OMER@2009-10-08 | OMER | -0.01902 | -26.6% | 0.5069% | -24.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00515 | -92.8% | 0.4777% | -23.3% | yes |
| 2021-08-05 | VNE@2018-07-02 | VNE | 0.01557 | 28.5% | 0.4435% | -21.6% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.01026 | -42.7% | -0.4384% | 21.3% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00715 | 59.3% | -0.4239% | 20.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.02 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **93,529**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
