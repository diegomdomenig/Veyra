# r2_nw41_rumor_unconfirmed_fade__k3

As main, starting at row k+3, 15 rows (past the rumour's short continuation).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.59 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.80 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 31% / -67% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0049 / -1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.62% / 2.45% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.63 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.37 | 0.41 |
| residual Sharpe after momentum and reversal | 0.59 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.79 |
| rank IC x 100 | -0.07 | -0.11 |
| IC t-stat | -0.35 | -0.74 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.30 |
| Sharpe, gross, best-net half-life | 0.63 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.39 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.59** | -0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.32 | 0.01 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.15 | -0.05 | 0.04 | -0.08 | -0.14 | 0.01 | -0.07 | 0.05 | -0.06 | 0.05 | 0.07 | 0.09 | 0.01 | -0.01 | 0.09 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.37 | -0.93% | 2.13% | 16.9% |
| 2 | 0.02 | 0.46 | 0.08% | 1.37% | 10.9% |
| 5 | 0.17 | 0.57 | 0.57% | 1.06% | 8.4% |
| 10 | 0.26 | 0.63 | 0.76% | 0.80% | 6.4% |
| 20 | 0.24 | 0.56 | 0.63% | 0.59% | 4.7% |
| 40 | 0.08 | 0.36 | 0.19% | 0.45% | 3.6% |
| 60 | -0.06 | 0.22 | -0.13% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | -0.06 | -0.06 | -0.07 | -0.07 | -0.08 | -0.11 | -0.11 | -0.11 | -0.13 | -0.08 | -0.08 | -0.11 | -0.07 | -0.08 | -0.11 | -0.13 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | 1.70 | 1.36 | 2.19 | 1.57 | 1.70 | 1.36 |
| 2013 | -0.25 | -0.23 | -0.58 | 0.76 | 0.13 | -0.23 | -0.58 |
| 2014 | 0.12 | 1.59 | 1.16 | 1.92 | 1.10 | 1.59 | 1.16 |
| 2015 | 0.04 | 1.80 | 1.31 | -0.23 | -1.07 | 1.80 | 1.31 |
| 2016 | -0.71 | 1.01 | 0.60 | 1.31 | 0.46 | 1.01 | 0.60 |
| 2017 | 0.82 | 1.93 | 1.45 | 0.40 | -0.47 | 1.93 | 1.45 |
| 2018 | 0.48 | -0.13 | -0.57 | -0.88 | -1.68 | -0.13 | -0.57 |
| 2019 | 0.39 | 1.36 | 0.93 | 0.83 | 0.05 | 1.36 | 0.93 |
| 2020 | 0.20 | -0.57 | -0.90 | 0.08 | -0.44 | -0.57 | -0.90 |
| 2021 | -0.99 | -0.43 | -0.66 | -0.91 | -1.25 | -0.43 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: -99% of the gross P&L (31% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.15% against 1.81%).
- Against the market: long side -0.62% a year (Sharpe -0.35), short side 2.45% (Sharpe 0.75; positive = its names lagged the market); long share -34%. Raw: long 7.23%, short -5.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | -0.88% | -0.71 | 0.18 |
| mid | 76% | 1.38% | 0.80 | 0.27 |
| high | 72% | 1.31% | 0.52 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.489% | -27.0% | 2517 |
| GME@2004-01-02 | GME | -0.283% | -15.6% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.201% | -11.1% | 2517 |
| FB@2012-05-18 | FB | -0.193% | -10.6% | 2162 |
| NFLX@2004-01-02 | NFLX | -0.158% | -8.7% | 2517 |
| LEAP@2005-06-29 |  | -0.155% | -8.6% | 564 |
| RIMM@2004-01-02 | BB | 0.139% | 7.6% | 2307 |
| JCP@2004-01-02 | JCP | 0.134% | 7.4% | 1385 |
| TLRY@2018-07-19 | TLRY | -0.119% | -6.6% | 588 |
| SOLR@2008-07-24 |  | 0.117% | 6.5% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01167 | 112.4% | -1.3121% | -7.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01179 | 103.9% | -1.2250% | -6.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00697 | 134.8% | -0.9396% | -5.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01306 | 64.9% | -0.8472% | -4.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01345 | 52.7% | -0.7090% | -3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00717 | 97.6% | -0.7001% | -3.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00763 | 87.7% | -0.6695% | -3.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01590 | -41.2% | 0.6553% | 3.6% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01312 | -49.1% | 0.6450% | 3.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00672 | 95.2% | -0.6402% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -211% of the gross P&L (40% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.29% against 1.45%).
- Against the market: long side -0.52% a year (Sharpe -0.28), short side 1.97% (Sharpe 0.46; positive = its names lagged the market); long share -36%. Raw: long 7.34%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | -1.05% | -0.66 | 0.19 |
| mid | 62% | 0.90% | 0.44 | 0.26 |
| high | 110% | 1.60% | 0.48 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.748% | -51.6% | 2284 |
| TSLA@2010-06-29 | TSLA | -0.359% | -24.8% | 2516 |
| LEAP@2005-06-29 |  | -0.318% | -22.0% | 564 |
| AAPL@2004-01-02 | AAPL | -0.222% | -15.3% | 2516 |
| RIMM@2004-01-02 | BB | 0.209% | 14.4% | 2306 |
| TLRY@2018-07-19 | TLRY | -0.188% | -12.9% | 587 |
| AMC@2013-12-18 | AMC | -0.154% | -10.7% | 1490 |
| SOLR@2008-07-24 |  | 0.154% | 10.6% | 506 |
| TDSC@2004-01-02 | DDD | 0.136% | 9.4% | 2433 |
| HOME@2016-08-04 |  | 0.129% | 8.9% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01928 | 134.8% | -2.5996% | -18.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02105 | 112.4% | -2.3657% | -16.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02098 | 92.7% | -1.9450% | -13.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01368 | 103.9% | -1.4220% | -9.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02363 | 51.1% | -1.2072% | -8.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01111 | 95.2% | -1.0579% | -7.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01536 | 67.9% | -1.0427% | -7.2% |  |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.03911 | 22.3% | -0.8732% | -6.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01413 | -57.2% | 0.8080% | 5.6% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01814 | -44.3% | 0.8032% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.42 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **79,179**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
