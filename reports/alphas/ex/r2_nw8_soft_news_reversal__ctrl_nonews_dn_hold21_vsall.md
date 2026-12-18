# r2_nw8_soft_news_reversal__ctrl_nonews_dn_hold21_vsall

Contrast for __dn_hold21_vsall: NONEWS drops (z[k] <= -1), held 21, against every other name at 0.

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.09 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.52 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 8.7% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.07% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.48 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.31 | 0.37 |
| residual Sharpe after momentum and reversal | 0.09 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.61 |
| rank IC x 100 | 0.08 | 0.28 |
| IC t-stat | 1.10 | 4.05 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.23 |
| Sharpe, gross, best-net half-life | 0.27 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.29 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.43 | **0.09** | -0.02 | 0.22 | 0.23 |
| unsmoothed (h0) | 0.31 | -0.11 | -0.01 | 0.25 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.37 | 0.10 | -0.04 | -0.03 | 0.07 | -0.17 | -0.35 | -0.01 | -0.16 | 0.09 | 0.23 | 0.14 | 0.17 | 0.03 | 0.29 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | 0.31 | -2.48% | 2.78% | 22.0% |
| 2 | -0.77 | 0.43 | -1.34% | 1.84% | 14.6% |
| 5 | -0.56 | 0.39 | -0.97% | 1.40% | 11.1% |
| 10 | -0.49 | 0.27 | -0.86% | 1.09% | 8.7% |
| 20 | -0.51 | 0.09 | -0.92% | 0.83% | 6.6% |
| 40 | -0.62 | -0.15 | -1.17% | 0.64% | 5.1% |
| 60 | -0.70 | -0.27 | -1.34% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.13 | 0.10 | 0.04 | 0.06 | 0.07 | 0.11 | 0.13 | 0.15 | 0.13 | 0.06 | 0.01 | 0.03 | 0.03 | 0.02 | 0.03 | 0.02 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.08 | -1.82 | 0.17 | -2.44 | -0.39 | -1.37 |
| 2013 | -0.15 | -0.23 | -1.98 | -0.80 | -3.37 | -0.34 | -1.38 |
| 2014 | -0.48 | -1.91 | -3.06 | -2.08 | -3.84 | -1.28 | -1.99 |
| 2015 | -0.11 | -0.57 | -1.80 | -0.51 | -2.35 | -0.82 | -1.58 |
| 2016 | 0.26 | 2.54 | 1.04 | 1.80 | -0.37 | 1.94 | 1.02 |
| 2017 | 0.29 | 0.31 | -1.21 | 0.59 | -1.64 | -0.15 | -1.10 |
| 2018 | 0.19 | 0.29 | -1.37 | 0.85 | -1.48 | 0.15 | -0.86 |
| 2019 | 0.45 | 1.65 | 0.28 | 0.91 | -1.10 | 1.51 | 0.69 |
| 2020 | 0.05 | 0.53 | -0.20 | 0.43 | -0.57 | 0.57 | 0.07 |
| 2021 | 0.33 | 1.94 | 0.90 | 1.75 | 0.26 | 1.41 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.43

- Top 1% of name-days: -34% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.87% against 0.75%).
- Against the market: long side 0.31% a year (Sharpe 0.30), short side 0.42% (Sharpe 0.43; positive = its names lagged the market); long share 42%. Raw: long 8.17%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.15% | 0.19 | 0.32 |
| mid | 47% | 0.35% | 0.34 | 0.33 |
| high | 33% | 0.24% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.040% | -5.4% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.038% | 5.1% | 2014 |
| AAPL@2004-01-02 | AAPL | -0.034% | -4.6% | 2517 |
| FB@2012-05-18 | FB | -0.033% | -4.4% | 2162 |
| BKS@2004-01-02 | BKS | 0.032% | 4.3% | 1654 |
| HTZ@2006-11-16 | HTZ | 0.032% | 4.3% | 2096 |
| NOW@2012-06-29 | NOW | 0.032% | 4.3% | 2142 |
| AMZN@2004-01-02 | AMZN | -0.030% | -4.1% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.029% | -3.9% | 901 |
| PAYC@2014-04-15 | PAYC | 0.029% | 3.9% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00106 | 281.1% | 0.2992% | 4.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00235 | -91.8% | -0.2159% | -2.9% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00167 | 110.5% | 0.1850% | 2.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00145 | 124.5% | 0.1808% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00126 | 112.4% | -0.1411% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1347% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1345% | -1.8% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00220 | -60.0% | -0.1322% | -1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00131 | 96.0% | -0.1256% | -1.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00163 | -73.9% | -0.1203% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -50% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.64% against 0.55%).
- Against the market: long side 0.19% a year (Sharpe 0.18), short side 0.34% (Sharpe 0.37; positive = its names lagged the market); long share 36%. Raw: long 8.06%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.04% | -0.04 | 0.32 |
| mid | 51% | 0.28% | 0.27 | 0.33 |
| high | 56% | 0.31% | 0.37 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.042% | -7.6% | 2517 |
| HTZ@2006-11-16 | HTZ | 0.037% | 6.8% | 2096 |
| BKS@2004-01-02 | BKS | 0.032% | 5.8% | 1654 |
| GME@2004-01-02 | GME | -0.031% | -5.6% | 2285 |
| WVE@2015-11-11 | WVE | -0.031% | -5.6% | 632 |
| SIG@2004-11-16 | SIG | 0.030% | 5.6% | 2517 |
| ECYT@2011-02-04 |  | 0.030% | 5.5% | 985 |
| NOW@2012-06-29 | NOW | 0.030% | 5.5% | 2142 |
| MXWL@2004-01-02 | MXWL | -0.030% | -5.4% | 901 |
| AAPL@2004-01-02 | AAPL | -0.029% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00094 | 281.1% | 0.2648% | 4.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00216 | -87.3% | -0.1882% | -3.4% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00198 | -91.8% | -0.1816% | -3.3% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00207 | -72.0% | -0.1491% | -2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00131 | 112.4% | -0.1469% | -2.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00231 | -62.2% | -0.1437% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00088 | 151.2% | -0.1333% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1302% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1228% | 2.2% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | 0.00239 | -51.0% | -0.1218% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.13 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **65,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
