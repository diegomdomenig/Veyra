# r2_ow23_forced_vs_chosen_selling__mf_h21_rank

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, rank transform.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.29 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.26 | 0.06 |
| residual Sharpe after momentum and reversal | 0.41 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.28 |
| rank IC x 100 | 0.32 | -0.03 |
| IC t-stat | 2.48 | -0.23 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.18 |
| Sharpe, gross, best-net half-life | 0.42 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.41** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.29 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.08 | -0.02 | 0.02 | 0.03 | 0.02 | -0.00 | -0.09 | 0.00 | 0.08 | 0.02 | 0.03 | 0.04 | -0.05 | 0.03 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 0.26 | -2.33% | 2.51% | 19.9% |
| 2 | -0.97 | 0.32 | -1.42% | 1.65% | 13.1% |
| 5 | -0.71 | 0.37 | -1.02% | 1.30% | 10.3% |
| 10 | -0.44 | 0.41 | -0.52% | 0.75% | 5.9% |
| 20 | -0.33 | 0.40 | -0.37% | 0.57% | 4.5% |
| 40 | -0.22 | 0.40 | -0.25% | 0.45% | 3.6% |
| 60 | -0.15 | 0.42 | -0.17% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.40 | 0.36 | 0.43 | 0.36 | 0.32 | 0.33 | 0.29 | 0.15 | 0.24 | 0.24 | 0.22 | 0.15 | 0.16 | 0.04 | 0.23 | 0.16 | 0.15 | 0.05 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.27 | -0.37 | -0.28 | -2.38 | 0.27 | -0.37 |
| 2013 | 0.36 | 0.42 | -0.29 | -0.51 | -2.69 | 0.42 | -0.29 |
| 2014 | 1.09 | 1.59 | 0.94 | 2.03 | -0.34 | 1.59 | 0.94 |
| 2015 | 0.85 | 1.32 | 0.70 | -0.82 | -2.82 | 1.32 | 0.70 |
| 2016 | 0.09 | -0.59 | -1.15 | 2.19 | 0.49 | -0.59 | -1.15 |
| 2017 | 0.77 | 0.98 | 0.31 | 0.80 | -1.67 | 0.98 | 0.31 |
| 2018 | 0.51 | 0.59 | -0.10 | 0.37 | -1.57 | 0.59 | -0.10 |
| 2019 | -0.32 | 0.83 | 0.26 | 0.97 | -1.21 | 0.83 | 0.26 |
| 2020 | -0.44 | -0.92 | -1.45 | -1.05 | -2.26 | -0.92 | -1.45 |
| 2021 | 0.07 | 0.48 | 0.10 | -0.21 | -1.55 | 0.48 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: 21% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.48% against 0.48%).
- Against the market: long side 0.32% a year (Sharpe 0.47), short side 0.17% (Sharpe 0.20; positive = its names lagged the market); long share 66%. Raw: long 8.19%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.06% | -0.08 | 0.28 |
| mid | 83% | 0.40% | 0.43 | 0.34 |
| high | 30% | 0.14% | 0.18 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | 0.040% | 8.3% | 1616 |
| MU@2004-01-02 | MU | 0.039% | 8.1% | 2517 |
| TTD@2016-09-21 | TTD | -0.034% | -7.1% | 1060 |
| RUBI@2014-04-02 | MGNI | 0.033% | 6.9% | 944 |
| TWP@2004-01-02 | TREX | -0.033% | -6.8% | 2517 |
| PLAY@2014-10-10 | PLAY | -0.032% | -6.6% | 1574 |
| TSLA@2010-06-29 | TSLA | -0.031% | -6.4% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.031% | 6.4% | 903 |
| MPCw@2011-06-23 | MPC | -0.031% | -6.4% | 2389 |
| BE@2018-07-25 | BE | -0.030% | -6.3% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00179 | 76.6% | -0.1367% | -2.8% |  |
| 2012-05-09 | CPWM@2004-01-02 | CPWM | -0.00591 | 21.9% | -0.1295% | -2.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00292 | 43.1% | -0.1258% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1180% | 2.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00170 | 68.6% | 0.1166% | 2.4% |  |
| 2016-08-08 | CRC@2014-12-01 | CRC | -0.00419 | 27.5% | -0.1151% | -2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00106 | 103.9% | -0.1097% | -2.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.00223 | 46.3% | -0.1035% | -2.1% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.00180 | 57.1% | -0.1026% | -2.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00104 | 96.0% | -0.1002% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -170% of the gross P&L (19% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.45% against 0.38%).
- Against the market: long side 0.27% a year (Sharpe 0.22), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 70%. Raw: long 6.47%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -149% | -0.57% | -0.52 | 0.19 |
| mid | 272% | 1.04% | 0.97 | 0.25 |
| high | -23% | -0.09% | -0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SVMK@2018-09-26 | MNTV | -0.111% | -29.0% | 476 |
| ADS@2004-01-02 | ADS | -0.085% | -22.3% | 2082 |
| ESV@2004-01-02 |  | -0.066% | -17.3% | 1379 |
| MNDL@2013-06-12 | APPS | -0.065% | -16.9% | 409 |
| AEL@2004-01-02 | AEL | -0.065% | -16.9% | 2082 |
| TDOC@2015-07-01 | TDOC | -0.062% | -16.3% | 1102 |
| MSA@2004-01-02 | MSA | -0.059% | -15.5% | 2082 |
| NVDA@2004-01-02 | NVDA | 0.054% | 14.2% | 2082 |
| MMYT@2010-08-12 | MMYT | 0.053% | 13.9% | 1046 |
| NOI@2004-01-02 | NOV | 0.048% | 12.6% | 2082 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | AXE@2004-01-02 | AXE | -0.12622 | -6.4% | 0.8066% | 21.2% |  |
| 2021-01-14 | AEL@2004-01-02 | AEL | -0.25513 | 2.4% | -0.6072% | -15.9% |  |
| 2016-07-08 | AXE@2004-01-02 | AXE | -0.12778 | 4.5% | -0.5704% | -15.0% |  |
| 2021-10-07 | SVMK@2018-09-26 | MNTV | -0.11593 | 4.9% | -0.5681% | -14.9% |  |
| 2018-09-18 | SPWRA@2008-09-30 | SPWR | -0.03702 | 14.7% | -0.5457% | -14.3% |  |
| 2016-06-30 | MSA@2004-01-02 | MSA | -0.13028 | 4.1% | -0.5291% | -13.9% |  |
| 2021-10-07 | AEOS@2004-01-02 | AEO | -0.10941 | 4.8% | -0.5210% | -13.7% |  |
| 2019-10-09 | PRO@2007-06-28 | PRO | -0.21964 | 2.2% | -0.4732% | -12.4% |  |
| 2013-03-20 | OKE@2004-01-02 | OKE | -0.18721 | 2.5% | -0.4715% | -12.4% |  |
| 2016-07-05 | AXE@2004-01-02 | AXE | -0.12819 | -3.6% | 0.4574% | 12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.30 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **27,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
