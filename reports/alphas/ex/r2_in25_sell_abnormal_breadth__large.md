# r2_in25_sell_abnormal_breadth__large

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 63 sessions, traded in the more liquid half only.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2013% / 14% / 407% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -3.54 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 25% |
| event IC (scored names only), mean / t-stat | -0.0034 / -3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.14 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | 0.14 |
| residual Sharpe after momentum and reversal | 0.32 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.21 |
| rank IC x 100 | -0.19 | -0.16 |
| IC t-stat | -3.54 | -2.83 |
| P&L t-stat, gross, unsmoothed | -0.23 | 0.46 |
| Sharpe, gross, best-net half-life | -0.01 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **0.32** | -0.27 | 0.01 | 0.47 |
| unsmoothed (h0) | -0.07 | 0.18 | -0.21 | 0.01 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.10 | -0.21 | -0.01 | 0.04 | -0.01 | -0.66 | -0.01 | -0.36 | -0.06 | 0.26 | 0.25 | 0.25 | 0.24 | -0.27 | 0.48 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.07 | -1.37% | 1.01% | 8.0% |
| 2 | -0.74 | -0.16 | -1.17% | 0.67% | 5.3% |
| 5 | -0.70 | -0.20 | -1.13% | 0.55% | 4.4% |
| 10 | -0.66 | -0.22 | -1.09% | 0.48% | 3.8% |
| 20 | -0.57 | -0.18 | -0.97% | 0.42% | 3.3% |
| 40 | -0.43 | -0.09 | -0.76% | 0.36% | 2.8% |
| 60 | -0.33 | -0.01 | -0.60% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.20 | -0.20 | -0.18 | -0.19 | -0.18 | -0.19 | -0.17 | -0.16 | -0.17 | -0.17 | -0.16 | -0.17 | -0.17 | -0.18 | -0.19 | -0.18 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -1.55 | -1.96 | -0.77 | -1.68 | -1.55 | -1.96 |
| 2013 | -0.23 | 0.12 | -0.32 | 0.16 | -1.01 | 0.12 | -0.32 |
| 2014 | -0.34 | -0.29 | -0.75 | -1.19 | -2.32 | -0.29 | -0.75 |
| 2015 | -0.38 | -1.89 | -2.24 | -1.86 | -2.79 | -1.89 | -2.24 |
| 2016 | 0.19 | 1.48 | 1.17 | 1.41 | 0.46 | 1.48 | 1.17 |
| 2017 | -0.32 | -1.16 | -1.55 | 0.06 | -0.95 | -1.16 | -1.55 |
| 2018 | -0.10 | 0.65 | 0.25 | 0.59 | -0.38 | 0.65 | 0.25 |
| 2019 | -0.13 | 1.38 | 1.03 | 0.41 | -0.50 | 1.38 | 1.03 |
| 2020 | -0.26 | -0.08 | -0.30 | 0.04 | -0.43 | -0.08 | -0.30 |
| 2021 | -0.05 | 0.45 | 0.19 | 0.11 | -0.55 | 0.45 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: -2013% of the gross P&L (14% of the absolute contributions); top 10 names: 407%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against -0.03%).
- Against the market: long side 0.17% a year (Sharpe 0.10), short side -0.19% (Sharpe -0.10; positive = its names lagged the market); long share -1030%. Raw: long 8.03%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -234% | 0.06% | 0.66 | 0.01 |
| mid | 444% | -0.11% | -0.12 | 0.33 |
| high | -110% | 0.03% | 0.02 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | 269.1% | 2284 |
| NVAX@2004-01-02 | NVAX | 0.064% | -255.1% | 907 |
| MU@2004-01-02 | MU | 0.057% | -227.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.055% | 219.8% | 2327 |
| PAYC@2014-04-15 | PAYC | 0.055% | -219.1% | 1380 |
| NVDA@2004-01-02 | NVDA | -0.055% | 219.0% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.052% | 207.7% | 653 |
| NIHD@2004-01-02 | NIHD | -0.051% | 203.9% | 420 |
| SQ@2015-11-19 | SQ | 0.050% | -198.7% | 973 |
| SNAP@2017-03-02 | SNAP | -0.047% | 187.4% | 652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00201 | 199.7% | -0.4018% | 160.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00231 | 103.9% | -0.2404% | 96.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00345 | 61.9% | -0.2132% | 85.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2010% | 80.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00141 | 140.1% | -0.1972% | 78.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00265 | 68.6% | -0.1820% | 72.8% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.00372 | -47.5% | 0.1767% | -70.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1747% | 69.9% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00230 | 73.1% | 0.1679% | -67.2% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.00287 | 52.7% | -0.1515% | 60.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -352% of the gross P&L (11% of the absolute contributions); top 10 names: 305%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.04% against -0.11%).
- Against the market: long side 0.07% a year (Sharpe 0.04), short side -0.17% (Sharpe -0.08; positive = its names lagged the market); long share -73%. Raw: long 7.93%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | 86% | -0.09% | -0.11 | 0.31 |
| high | 14% | -0.01% | -0.01 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.110% | 102.9% | 2249 |
| AVII@2004-01-02 | SRPT | -0.079% | 74.4% | 2225 |
| NVTA@2015-02-12 | NVTA | -0.079% | 74.2% | 699 |
| NVDA@2004-01-02 | NVDA | -0.060% | 56.4% | 2517 |
| SAM@2004-01-02 | SAM | -0.045% | 42.0% | 1386 |
| CD@2004-01-02 | CAR | 0.043% | -40.1% | 2220 |
| CLR@2007-05-15 | CLR | 0.041% | -38.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.039% | -36.3% | 1462 |
| AMC@2013-12-18 | AMC | -0.038% | 35.7% | 559 |
| CCL@2004-01-02 | CCL | -0.037% | 34.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00206 | 199.7% | -0.4105% | 38.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00292 | 134.8% | -0.3935% | 37.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00284 | 103.9% | -0.2947% | 27.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00296 | 92.7% | -0.2741% | 25.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00299 | 68.6% | -0.2049% | 19.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00295 | 67.9% | -0.2001% | 18.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00293 | -60.0% | 0.1758% | -16.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00227 | 73.1% | 0.1658% | -15.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00166 | 95.2% | -0.1583% | 14.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1554% | 14.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.15 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **52,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
