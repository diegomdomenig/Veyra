# r2_ps42_extreme_day_info_split__1530_ts_fz4

__1530_ts with the fade only on |z| > 4 (the follow on |z| > 3).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 31% / 11% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.94 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 0.74 | 0.78 |
| residual Sharpe after momentum and reversal | 0.94 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.93 |
| rank IC x 100 | 0.07 | 0.11 |
| IC t-stat | 0.63 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.20 | 2.46 |
| Sharpe, gross, best-net half-life | 0.78 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.68 |
| best-net half-life | 40 | 60 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.94** | 0.02 | -0.15 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.73 | -0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.02 | 0.02 | -0.06 | 0.06 | 0.22 | 0.06 | 0.09 | 0.07 | -0.11 | -0.05 | -0.03 | -0.01 | 0.02 | 0.08 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.74 | -3.57% | 10.05% | 79.7% |
| 2 | 0.13 | 0.87 | 0.78% | 4.23% | 33.6% |
| 5 | -0.01 | 0.66 | -0.04% | 2.56% | 20.3% |
| 10 | 0.20 | 0.79 | 0.59% | 1.46% | 11.6% |
| 20 | 0.18 | 0.68 | 0.35% | 0.75% | 6.0% |
| 40 | 0.34 | 0.78 | 0.59% | 0.51% | 4.0% |
| 60 | 0.31 | 0.73 | 0.55% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.09 | -0.01 | -0.02 | 0.09 | 0.01 | 0.08 | 0.07 | -0.01 | -0.04 | 0.16 | 0.09 | 0.12 | -0.03 | 0.06 | 0.08 | 0.06 | 0.06 | -0.04 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.54 | 0.69 | 1.70 | 0.45 | 1.98 | 1.40 |
| 2013 | 0.05 | 2.82 | 1.41 | 3.44 | 1.55 | 0.01 | -0.59 |
| 2014 | -0.41 | 0.84 | -0.23 | -0.95 | -2.56 | 0.53 | 0.10 |
| 2015 | 0.26 | 0.03 | -0.92 | 1.04 | -0.43 | 0.41 | -0.07 |
| 2016 | 0.18 | 1.75 | 0.87 | 1.02 | -0.21 | 0.38 | -0.17 |
| 2017 | -0.08 | 0.14 | -1.02 | 0.50 | -0.96 | 0.80 | 0.34 |
| 2018 | -0.20 | 0.09 | -0.98 | -0.47 | -1.95 | 1.16 | 0.66 |
| 2019 | -0.20 | -0.72 | -1.65 | -0.57 | -1.55 | 0.57 | 0.16 |
| 2020 | 1.23 | 0.89 | 0.25 | 1.37 | 0.54 | 0.92 | 0.61 |
| 2021 | -0.03 | 1.52 | 1.20 | 1.01 | 0.46 | 1.25 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 78% of the gross P&L (31% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 4.48% against 5.18%).
- Against the market: long side 1.96% a year (Sharpe 0.43), short side 3.20% (Sharpe 0.75; positive = its names lagged the market); long share 38%. Raw: long 5.69%, short -0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.56% | 0.54 | 0.23 |
| mid | 43% | 2.22% | 0.61 | 0.23 |
| high | 27% | 1.40% | 0.50 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TK@2004-01-02 | TK | -0.382% | -7.4% | 282 |
| APLS@2017-11-09 | APLS | 0.345% | 6.6% | 55 |
| GME@2004-01-02 | GME | 0.312% | 6.0% | 226 |
| BBIO@2019-06-27 | BBIO | 0.241% | 4.6% | 19 |
| FIZ@2004-01-02 | FIZZ | 0.226% | 4.4% | 223 |
| AUPH@2014-09-02 | AUPH | -0.196% | -3.8% | 118 |
| BBBY@2004-01-02 | BBBY | -0.172% | -3.3% | 315 |
| RTRX@2014-01-10 | TVTX | 0.171% | 3.3% | 239 |
| IMGN@2004-01-02 | IMGN | 0.171% | 3.3% | 423 |
| ECYT@2011-02-04 |  | -0.166% | -3.2% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.06865 | -72.0% | 4.9414% | 9.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02891 | 134.8% | 3.8978% | 7.5% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.09510 | -27.8% | -2.6449% | -5.1% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | -0.07010 | -37.2% | 2.6070% | 5.0% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.03824 | -58.4% | -2.2346% | -4.3% |  |
| 2021-01-27 | AMCXV@2011-06-16 | AMCX | -0.11441 | -19.3% | 2.2106% | 4.3% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.04870 | 40.2% | 1.9565% | 3.8% |  |
| 2018-03-29 | ACXM@2004-01-02 | ACXM | -0.08735 | -19.0% | 1.6629% | 3.2% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.04489 | -33.0% | 1.4806% | 2.9% |  |
| 2021-09-16 | AERI@2013-10-25 | AERI | -0.06341 | -21.4% | 1.3572% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 48% of the gross P&L (17% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 6.04% against 6.59%).
- Against the market: long side 0.10% a year (Sharpe 0.02), short side 6.45% (Sharpe 0.99; positive = its names lagged the market); long share 2%. Raw: long 1.78%, short 4.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 2.16% | 0.41 | 0.16 |
| mid | 57% | 3.78% | 0.76 | 0.15 |
| high | 10% | 0.64% | 0.16 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DCPH@2017-09-28 | DCPH | -0.596% | -9.0% | 10 |
| GME@2004-01-02 | GME | 0.516% | 7.8% | 12 |
| BBIO@2019-06-27 | BBIO | 0.511% | 7.8% | 6 |
| NAK@2004-11-04 | NAK | 0.387% | 5.9% | 5 |
| ICPT@2012-10-11 | ICPT | 0.329% | 5.0% | 38 |
| BBBY@2004-01-02 | BBBY | -0.302% | -4.6% | 14 |
| BSFT@2010-06-16 | BSFT | 0.297% | 4.5% | 27 |
| TK@2004-01-02 | TK | -0.296% | -4.5% | 26 |
| FIZ@2004-01-02 | FIZZ | 0.296% | 4.5% | 22 |
| CATM@2007-12-11 | CATM | 0.287% | 4.4% | 45 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.04670 | 134.8% | 6.2972% | 9.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.07343 | 79.9% | -5.8711% | -8.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.07822 | -72.0% | 5.6308% | 8.6% |  |
| 2012-05-22 | NAK@2004-11-04 | NAK | -0.10706 | -33.0% | 3.5311% | 5.4% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.09510 | -27.8% | -2.6449% | -4.0% |  |
| 2021-01-27 | AMCXV@2011-06-16 | AMCX | -0.13542 | -19.3% | 2.6166% | 4.0% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.05876 | 40.2% | 2.3607% | 3.6% |  |
| 2020-04-13 | MOV@2004-01-02 | MOV | 0.13376 | -17.3% | -2.3205% | -3.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.04561 | -49.7% | -2.2660% | -3.4% |  |
| 2012-05-14 | KEM@2010-06-22 | KEM | -0.19328 | -11.2% | 2.1689% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.03 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **38,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
