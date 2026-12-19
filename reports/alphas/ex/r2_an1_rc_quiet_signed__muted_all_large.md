# r2_an1_rc_quiet_signed__muted_all_large

As muted_all, ranks 1-1,000 only.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.43 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 22% / 4% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 1.41% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.55 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.55 |
| residual Sharpe after momentum and reversal | 0.43 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.61 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 1.63 | 2.80 |
| P&L t-stat, gross, unsmoothed | 1.02 | 1.78 |
| Sharpe, gross, best-net half-life | 0.59 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.09 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.59 | **0.43** | 0.02 | 0.10 | 0.04 |
| unsmoothed (h0) | 0.33 | 0.19 | 0.03 | 0.26 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.18 | 0.06 | 0.02 | -0.00 | 0.03 | 0.06 | -0.22 | -0.01 | -0.09 | -0.04 | 0.04 | 0.01 | 0.04 | -0.01 | 0.09 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.33 | -5.29% | 6.90% | 54.8% |
| 2 | -0.56 | 0.24 | -2.63% | 3.51% | 27.9% |
| 5 | -0.30 | 0.34 | -1.15% | 2.18% | 17.3% |
| 10 | -0.11 | 0.44 | -0.34% | 1.41% | 11.2% |
| 20 | 0.06 | 0.53 | 0.14% | 0.90% | 7.1% |
| 40 | 0.16 | 0.59 | 0.33% | 0.61% | 4.8% |
| 60 | 0.16 | 0.57 | 0.30% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.02 | -0.02 | -0.00 | 0.05 | 0.05 | 0.01 | 0.04 | 0.01 | 0.02 | -0.01 | 0.01 | 0.01 | -0.02 | -0.01 | 0.05 | 0.03 | 0.03 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.50 | 1.06 | 0.75 | -0.72 | 1.50 | 1.06 |
| 2013 | 0.15 | 0.28 | -0.24 | 0.13 | -1.48 | 0.28 | -0.24 |
| 2014 | -0.03 | 1.57 | 1.13 | -0.93 | -2.18 | 1.57 | 1.13 |
| 2015 | 0.09 | -0.37 | -0.84 | 1.23 | -0.16 | -0.37 | -0.84 |
| 2016 | 0.02 | -0.71 | -1.18 | -0.64 | -1.96 | -0.71 | -1.18 |
| 2017 | -0.06 | 1.86 | 1.38 | 1.32 | -0.22 | 1.86 | 1.38 |
| 2018 | 0.10 | -0.06 | -0.56 | 0.94 | -0.47 | -0.06 | -0.56 |
| 2019 | -0.01 | -0.61 | -1.06 | 0.45 | -1.05 | -0.61 | -1.06 |
| 2020 | 0.20 | -0.06 | -0.39 | 0.40 | -0.47 | -0.06 | -0.39 |
| 2021 | 0.08 | 2.51 | 2.16 | 0.00 | -0.97 | 2.51 | 2.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.59

- Top 1% of name-days: 20% of the gross P&L (22% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.24% against 1.18%).
- Against the market: long side -0.26% a year (Sharpe -0.11), short side 1.41% (Sharpe 0.58; positive = its names lagged the market); long share -23%. Raw: long 7.62%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.13% | 0.33 | 0.03 |
| mid | 64% | 0.76% | 0.82 | 0.21 |
| high | 24% | 0.29% | 0.16 | 0.76 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.204% | -17.2% | 2496 |
| GPRO@2014-06-26 | GPRO | -0.117% | -9.8% | 991 |
| RIG@2004-01-02 | RIG | 0.107% | 9.1% | 1929 |
| GG@2004-01-02 |  | -0.093% | -7.8% | 1653 |
| TRGP@2010-12-07 | TRGP | 0.092% | 7.8% | 1875 |
| ATHL@2013-08-02 |  | 0.091% | 7.7% | 75 |
| NTNX@2016-09-30 | NTNX | -0.087% | -7.4% | 1051 |
| EOG@2004-01-02 | EOG | 0.085% | 7.1% | 2517 |
| VRX@2004-01-02 | BHC | 0.084% | 7.1% | 2511 |
| AMD@2004-01-02 | AMD | 0.084% | 7.1% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | APA@2004-01-02 | APA | 0.01520 | -53.9% | -0.8185% | -6.9% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.02375 | 24.8% | 0.5892% | 5.0% |  |
| 2020-03-16 | APA@2004-01-02 | APA | 0.01416 | -32.3% | -0.4581% | -3.9% |  |
| 2019-07-24 | SNAP@2017-03-02 | SNAP | 0.02004 | 18.7% | 0.3757% | 3.2% |  |
| 2020-03-11 | APA@2004-01-02 | APA | 0.01520 | -23.5% | -0.3578% | -3.0% |  |
| 2020-03-24 | APA@2004-01-02 | APA | 0.01197 | 29.5% | 0.3527% | 3.0% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00696 | -46.9% | 0.3263% | 2.8% |  |
| 2012-07-25 | RVBD@2006-09-21 | RVBD | 0.01192 | 25.9% | 0.3088% | 2.6% |  |
| 2021-12-03 | DASH@2020-12-09 | DASH | 0.06059 | -5.1% | -0.3067% | -2.6% |  |
| 2015-10-23 | CFG@2014-09-24 | CFG | 0.04934 | 5.9% | 0.2913% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -45% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 2.10% against 1.86%).
- Against the market: long side 0.09% a year (Sharpe 0.02), short side 1.75% (Sharpe 0.36; positive = its names lagged the market); long share 5%. Raw: long 8.20%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.26% | 0.23 | 0.02 |
| mid | 86% | 1.60% | 0.56 | 0.18 |
| high | 0% | 0.00% | 0.00 | 0.79 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.634% | 34.1% | 294 |
| VRX@2004-01-02 | BHC | 0.346% | 18.6% | 182 |
| TSLA@2010-06-29 | TSLA | -0.338% | -18.1% | 322 |
| ITMN@2004-01-02 | ITMN | -0.327% | -17.6% | 20 |
| ECA@2004-01-02 | ECA | 0.309% | 16.6% | 269 |
| MRO@2004-01-02 | MRO | 0.294% | 15.8% | 354 |
| APA@2004-01-02 | APA | -0.286% | -15.3% | 341 |
| PXD@2004-01-02 | PXD | 0.271% | 14.5% | 389 |
| VRTX@2004-01-02 | VRTX | -0.265% | -14.2% | 160 |
| CSTM@2013-05-23 | CSTM | -0.261% | -14.0% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.08636 | 35.4% | -3.0578% | -16.4% |  |
| 2021-06-08 | APPN@2017-05-25 | APPN | -0.13985 | 18.1% | -2.5282% | -13.6% |  |
| 2019-06-18 | SNAP@2017-03-02 | SNAP | 0.21341 | 9.7% | 2.0632% | 11.1% |  |
| 2021-08-27 | BILL@2019-12-12 | BILL | 0.06689 | 29.6% | 1.9828% | 10.7% |  |
| 2021-06-25 | NKE@2004-01-02 | NKE | -0.10254 | 15.5% | -1.5927% | -8.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01132 | 134.8% | -1.5265% | -8.2% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.02730 | -53.9% | -1.4707% | -7.9% |  |
| 2021-08-09 | MRNA@2018-12-07 | MRNA | -0.08451 | 17.1% | -1.4452% | -7.8% |  |
| 2014-11-19 | CSTM@2013-05-23 | CSTM | 0.09483 | -14.5% | -1.3747% | -7.4% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.03163 | 42.4% | -1.3425% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.09 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **88,335**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
